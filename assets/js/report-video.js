(() => {
  const MOBILE_QUERY = '(max-width: 768px)';
  const VIDEO_ID_PATTERN = /^[A-Za-z0-9_-]{11}$/;
  const PLAY_SVG =
    '<svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><polygon points="6 4 20 12 6 20 6 4"></polygon></svg>';

  /**
   * Extract a valid 11-character YouTube video ID from common YouTube URL formats.
   * Supports youtu.be/<id>, youtube.com/watch?v=<id>, /shorts/<id>, /embed/<id>.
   */
  const YOUTUBE_HOSTS = new Set(['youtube.com', 'm.youtube.com', 'youtube-nocookie.com']);
  const PATH_PREFIXES = new Set(['shorts', 'embed', 'live']);

  function parseUrlSafe(value) {
    try {
      return new URL(value);
    } catch {
      return null;
    }
  }

  function extractIdFromParsedUrl(parsed) {
    const host = parsed.hostname.replace(/^www\./, '').toLowerCase();
    const segments = parsed.pathname.split('/').filter(Boolean);
    if (host === 'youtu.be') return segments[0] || '';
    if (!YOUTUBE_HOSTS.has(host)) return '';
    if (segments[0] === 'watch') return parsed.searchParams.get('v') || '';
    if (PATH_PREFIXES.has(segments[0])) return segments[1] || '';
    return '';
  }

  function extractYouTubeId(rawUrl) {
    if (typeof rawUrl !== 'string') return '';
    const trimmed = rawUrl.trim();
    if (VIDEO_ID_PATTERN.test(trimmed)) return trimmed;
    const parsed = parseUrlSafe(trimmed);
    if (!parsed) return '';
    const candidate = extractIdFromParsedUrl(parsed);
    return VIDEO_ID_PATTERN.test(candidate) ? candidate : '';
  }

  function resolveInitialMode(landscapeId, shortsId, isMobile) {
    if (landscapeId && shortsId) {
      return isMobile ? 'shorts' : 'landscape';
    }
    if (shortsId) return 'shorts';
    if (landscapeId) return 'landscape';
    return '';
  }

  function buildEmbedUrl(videoId) {
    return `https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1&rel=0&modestbranding=1`;
  }

  function buildWatchUrl(videoId, mode) {
    return mode === 'shorts' ? `https://www.youtube.com/shorts/${videoId}` : `https://youtu.be/${videoId}`;
  }

  function buildThumbnailUrl(videoId, highRes) {
    return `https://i.ytimg.com/vi/${videoId}/${highRes ? 'maxresdefault' : 'hqdefault'}.jpg`;
  }

  function createThumbnailImage(videoId, toolName, isShorts) {
    const img = document.createElement('img');
    img.className = 'report-video-thumb';
    img.alt = `${toolName} ${isShorts ? 'ショート動画' : '解説動画'}サムネイル`;
    img.loading = 'lazy';
    img.decoding = 'async';
    img.src = buildThumbnailUrl(videoId, true);

    const applyFallback = () => {
      if (!img.dataset.fallbackApplied) {
        img.dataset.fallbackApplied = '1';
        img.src = buildThumbnailUrl(videoId, false);
      }
    };
    img.addEventListener('load', () => {
      if (img.naturalWidth <= 120) applyFallback();
    });
    img.addEventListener('error', applyFallback);
    return img;
  }

  function createEmbedIframe(videoId, toolName, isShorts) {
    const iframe = document.createElement('iframe');
    iframe.className = 'report-video-iframe';
    iframe.src = buildEmbedUrl(videoId);
    iframe.title = `${toolName} ${isShorts ? 'ショート動画' : '解説動画'}`;
    iframe.allow =
      'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    iframe.allowFullscreen = true;
    return iframe;
  }

  function createFacadeButton(videoId, toolName, isShorts, onPlay) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'report-video-facade';
    btn.setAttribute('aria-label', `${toolName} の${isShorts ? 'ショート動画' : '解説動画'}を再生`);

    const img = createThumbnailImage(videoId, toolName, isShorts);
    const scrim = document.createElement('span');
    scrim.className = 'report-video-scrim';
    scrim.setAttribute('aria-hidden', 'true');

    const playIcon = document.createElement('span');
    playIcon.className = 'report-video-play-btn';
    playIcon.setAttribute('aria-hidden', 'true');
    playIcon.innerHTML = PLAY_SVG;

    const caption = document.createElement('span');
    caption.className = 'report-video-play-caption';
    caption.textContent = isShorts ? 'ショート動画を再生 (9:16)' : '解説動画を再生 (16:9)';

    btn.append(img, scrim, playIcon, caption);
    btn.addEventListener('click', onPlay);
    return btn;
  }

  function initVideoCard(card) {
    const landscapeId = extractYouTubeId(card.dataset.youtubeUrl || '');
    const shortsId = extractYouTubeId(card.dataset.shortsUrl || '');
    if (!landscapeId && !shortsId) {
      card.hidden = true;
      return;
    }

    const toolName = card.dataset.toolName || '解説動画';
    const stage = card.querySelector('[data-video-stage]');
    const externalLink = card.querySelector('[data-video-external-link]');
    const toggleBtns = Array.from(card.querySelectorAll('[data-video-mode]'));
    if (!stage) return;

    const mql = typeof window.matchMedia === 'function' ? window.matchMedia(MOBILE_QUERY) : null;
    let userOverride = false;
    let currentMode = resolveInitialMode(landscapeId, shortsId, Boolean(mql?.matches));

    function renderFacade() {
      const isShorts = currentMode === 'shorts';
      const videoId = isShorts ? shortsId || landscapeId : landscapeId || shortsId;
      stage.classList.toggle('is-shorts', isShorts);
      stage.classList.toggle('is-landscape', !isShorts);

      if (externalLink) {
        externalLink.href = buildWatchUrl(videoId, currentMode);
      }
      for (const btn of toggleBtns) {
        const isActive = btn.dataset.videoMode === currentMode;
        btn.classList.toggle('is-active', isActive);
        btn.setAttribute('aria-pressed', isActive ? 'true' : 'false');
      }

      const facade = createFacadeButton(videoId, toolName, isShorts, () => {
        stage.replaceChildren(createEmbedIframe(videoId, toolName, isShorts));
      });
      stage.replaceChildren(facade);
    }

    for (const btn of toggleBtns) {
      btn.addEventListener('click', () => {
        const nextMode = btn.dataset.videoMode;
        if (!nextMode || nextMode === currentMode) return;
        userOverride = true;
        currentMode = nextMode;
        renderFacade();
      });
    }

    if (mql && landscapeId && shortsId && typeof mql.addEventListener === 'function') {
      mql.addEventListener('change', (ev) => {
        if (userOverride) return;
        const nextMode = ev.matches ? 'shorts' : 'landscape';
        if (nextMode !== currentMode) {
          currentMode = nextMode;
          renderFacade();
        }
      });
    }

    renderFacade();
  }

  function initAll() {
    if (typeof document === 'undefined') return;
    const cards = document.querySelectorAll('.report-video-card');
    for (const card of cards) {
      initVideoCard(card);
    }
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', initAll);
    } else {
      initAll();
    }
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
      extractYouTubeId,
      resolveInitialMode,
      buildEmbedUrl,
      buildWatchUrl,
      buildThumbnailUrl,
    };
  }
})();
