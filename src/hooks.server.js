/** @type {import('@sveltejs/kit/hooks').Handle} */
export async function handle({ event, resolve }) {
    // Staging only (NOINDEX=true, never set on production): add a noindex tag to the HTML.
    // Needed because pre-built pages such as the articles are served as files and never get
    // the X-Robots-Tag header below. The setting must be present when the site is built.
    const noindex = process.env.NOINDEX === 'true';
    const response = await resolve(event, noindex ? {
        transformPageChunk: ({ html }) =>
            html.replace('<head>', '<head>\n\t<meta name="robots" content="noindex, nofollow">')
    } : undefined);

    // Security headers
    response.headers.set('X-Content-Type-Options', 'nosniff');
    response.headers.set('X-Frame-Options', 'DENY');
    response.headers.set('X-XSS-Protection', '1; mode=block');
    response.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');
    response.headers.set('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');

    // HSTS - only in production
    if (!import.meta.env.DEV) {
        response.headers.set(
            'Strict-Transport-Security',
            'max-age=31536000; includeSubDomains'
        );
    }

    // Content Security Policy
    // Allowing inline styles/scripts for SvelteKit, Cloudinary images, and analytics
    response.headers.set(
        'Content-Security-Policy',
        [
            "default-src 'self'",
            "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://*.googletagmanager.com https://*.google-analytics.com https://www.google.com https://cdn.usefathom.com https://connect.facebook.net https://www.facebook.com",
            "style-src 'self' 'unsafe-inline'",
            "img-src 'self' data: https: blob:",
            "media-src 'self' https://ddseu0ssi.mo.cloudinary.net",
            "font-src 'self' data:",
            "connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com https://*.doubleclick.net https://cdn.usefathom.com https://www.facebook.com",
            "frame-src https://www.googletagmanager.com https://www.facebook.com",
            "frame-ancestors 'none'",
            "base-uri 'self'",
            "form-action 'self'"
        ].join('; ')
    );

    // Staging only: keep search engines from indexing the copy of the site.
    // Set NOINDEX=true on the staging service. Never set it on production.
    if (noindex) {
        response.headers.set('X-Robots-Tag', 'noindex, nofollow');
    }

    return response;
}
