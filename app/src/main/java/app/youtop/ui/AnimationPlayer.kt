package app.youtop.ui

import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Color as AndroidColor
import android.os.Handler
import android.os.Looper
import android.view.View
import android.view.ViewGroup
import android.webkit.JavascriptInterface
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.viewinterop.AndroidView
import java.io.ByteArrayInputStream
import java.io.InputStream

// A lesson's "Animation": a storyboard (drawings that move, and the voice that moves them) played
// by the small web page in assets/anim. The page is code, not a film: tools/anim makes the
// storyboard, and the same page shows it here and in the tool's preview.

/** What the Animation tab is doing, and the buttons' way to tell it what to do. */
class AnimationState {
    /** Seconds; 0 until the page has laid the film out. */
    var duration by mutableFloatStateOf(0f)
        internal set
    var position by mutableFloatStateOf(0f)
        internal set
    var playing by mutableStateOf(false)
        internal set
    var ended by mutableStateOf(false)
        internal set
    /** The storyboard could not be shown (a damaged file, or a phone without a web view). */
    var failed by mutableStateOf(false)
        internal set
    internal var ready by mutableStateOf(false)
    internal var view: WebView? = null
    /** The owner paused it by hand: it then waits for them, whatever opens and closes over it. */
    internal var held by mutableStateOf(false)

    /** A new page is about to load: nothing the last one said holds any more. */
    internal fun reset() { ready = false; failed = false; ended = false; playing = false; position = 0f; held = false }

    val progress: Float get() = if (duration > 0f) (position / duration).coerceIn(0f, 1f) else 0f

    private fun run(js: String) {
        if (ready) view?.evaluateJavascript("window.YouTopAnim && YouTopAnim.$js", null)
    }

    fun play() = run("play()")
    fun pause() = run("pause()")
    fun toggle() { if (playing) { held = true; pause() } else { held = false; play() } }
    fun replay() { held = false; run("replay()") }
    fun seekTo(fraction: Float) = run("seek(${fraction.coerceIn(0f, 1f) * duration})")
    internal fun speed(rate: Float) = run("rate($rate)")
    internal fun mute(muted: Boolean) = run("mute($muted)")
}

/** The page talks to the app through these three calls, on a thread of its own. */
private class Bridge(private val state: AnimationState, private val onEnded: () -> Unit) {
    private val main = Handler(Looper.getMainLooper())

    @JavascriptInterface
    fun ready(duration: Double) { main.post { state.failed = false; state.duration = duration.toFloat(); state.ready = true } }

    @JavascriptInterface
    fun state(playing: Boolean, ended: Boolean, position: Double) {
        main.post { state.playing = playing; state.ended = ended; state.position = position.toFloat() }
    }

    @JavascriptInterface
    fun ended() { main.post { onEnded() } }

    @JavascriptInterface
    fun failed(why: String) { main.post { state.failed = true } }
}

private const val HOST = "anim.youtop.invalid"

private fun mime(path: String) = when (path.substringAfterLast('.')) {
    "html" -> "text/html"
    "js" -> "text/javascript"
    "css" -> "text/css"
    "json" -> "application/json"
    "woff2" -> "font/woff2"
    else -> "application/octet-stream"
}

private fun missing() = WebResourceResponse("text/plain", "utf-8", 404, "Not found", emptyMap(), ByteArrayInputStream(ByteArray(0)))

/**
 * The page may load two things only: the player from the app's assets and this lesson's
 * storyboard. Everything else, the whole internet included, is answered "not found".
 */
private class Files(private val context: Context, private val storyboard: () -> InputStream?) : WebViewClient() {
    override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): WebResourceResponse {
        val url = request.url
        val path = url.path.orEmpty()
        if (url.host != HOST) return missing()
        return runCatching {
            when {
                path == "/data.json" -> storyboard()?.let { WebResourceResponse("application/json", "utf-8", it) }
                path.startsWith("/player/") && ".." !in path ->
                    WebResourceResponse(mime(path), if (path.endsWith(".woff2")) null else "utf-8", context.assets.open("anim/" + path.removePrefix("/player/")))
                else -> null
            }
        }.getOrNull() ?: missing()
    }

    override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest) = true
}

/**
 * Plays a storyboard. [storyboard] opens the lesson's animation file (the storyboard with its
 * voice and pictures inside). The film runs while [play] is true and waits otherwise; a tap
 * pauses and resumes it. Touches never reach the page, so swiping to the next lesson works over it.
 */
@SuppressLint("SetJavaScriptEnabled")
@Composable
fun AnimationPlayer(
    storyboard: () -> InputStream?,
    state: AnimationState,
    play: Boolean,
    speed: Float,
    muted: Boolean,
    onEnded: () -> Unit,
    modifier: Modifier = Modifier,
    /** False while something lies over the film (a question, the circles): taps are not for it then. */
    interactive: Boolean = true,
) {
    val ended = rememberUpdatedState(onEnded)
    val open = rememberUpdatedState(storyboard)
    Box(modifier) {
        AndroidView(
            factory = { context ->
                state.reset()
                runCatching {
                    WebView(context).apply {
                        // Without this a web view tells its page that the screen is 0 high, and a page
                        // that fits itself to the screen (as the film does) shrinks to nothing: all black.
                        layoutParams = ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT)
                        setBackgroundColor(AndroidColor.rgb(0x0C, 0x0B, 0x0A))
                        overScrollMode = View.OVER_SCROLL_NEVER
                        isVerticalScrollBarEnabled = false
                        isHorizontalScrollBarEnabled = false
                        settings.javaScriptEnabled = true
                        settings.mediaPlaybackRequiresUserGesture = false
                        // The film is laid out in its own fixed units: the phone's text size must not stretch it.
                        settings.textZoom = 100
                        settings.allowFileAccess = false
                        settings.allowContentAccess = false
                        addJavascriptInterface(Bridge(state) { ended.value() }, "YouTopHost")
                        webViewClient = Files(context.applicationContext) { open.value() }
                        state.view = this
                        loadUrl("https://$HOST/player/app.html")
                    }
                }.getOrElse {
                    // A phone whose web view is missing or being updated: say so instead of crashing.
                    state.failed = true
                    View(context)
                }
            },
            onRelease = { view ->
                state.view = null
                state.ready = false
                (view as? WebView)?.apply { stopLoading(); loadUrl("about:blank"); destroy() }
            },
            modifier = Modifier.fillMaxSize(),
        )
        // Over the page: a tap pauses or plays, and a swipe passes on to the feed.
        if (interactive) Box(Modifier.fillMaxSize().pointerInput(Unit) { detectTapGestures { state.toggle() } })
    }
    // The voice follows what the lesson page wants, from the moment the film is laid out. A film
    // that has ended, or that the owner paused, does not start again by itself.
    LaunchedEffect(state.ready, play) {
        if (!state.ready) return@LaunchedEffect
        if (!play) state.pause() else if (!state.ended && !state.held) state.play()
    }
    // The screen stays on while the film plays (the narrator, which keeps it on otherwise, is silent).
    LaunchedEffect(state.playing, state.ready) { state.view?.keepScreenOn = state.playing }
    LaunchedEffect(state.ready, speed) { state.speed(speed) }
    LaunchedEffect(state.ready, muted) { state.mute(muted) }
    DisposableEffect(Unit) { onDispose { state.pause() } }
}
