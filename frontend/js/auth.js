function authView(mode) {
  const register = mode === 'register';

  // Render the new marketing landing page
  if (mode === 'index') {
    return landingView();
  }

  return `
    <main class="auth-screen">
      <section class="card auth-card">

        ${brand()}

        <h1>${register ? 'Create account' : 'Welcome back'}</h1>

        <p class="muted">
          ${register
            ? 'Set up your personal study workspace.'
            : 'Log in to your study workspace.'}
        </p>

        <div id="auth-message"></div>

        <form data-submit="${mode}">

          ${register
            ? field(
                'Name',
                'name',
                'text',
                '',
                'required maxlength="100" autocomplete="name"'
              )
            : ''}

          ${field(
            'Email',
            'email',
            'email',
            '',
            'required autocomplete="email"'
          )}

          ${field(
            'Password',
            'password',
            'password',
            '',
            `required minlength="8" maxlength="128"
             autocomplete="${register
               ? 'new-password'
               : 'current-password'}"`
          )}

          <button class="btn" type="submit">
            ${register ? 'Create account' : 'Log in'}
          </button>

        </form>

        <p class="switch">
          ${register
            ? 'Already registered? '
            : 'New to EduAdapt? '}

          <a href="${register ? 'login' : 'register'}.html">
            ${register ? 'Log in' : 'Create account'}
          </a>
        </p>

      </section>
    </main>
  `;
}