function landingView() {
  const features = [
    ['subjects', 'Subject Management',
      'Organize subjects, units, topics, priorities and deadlines.'],

    ['planner', 'Smart Study Planner',
      'Generate personalized study plans based on your academic priorities.'],

    ['calendar', 'Academic Calendar',
      'Keep track of upcoming study sessions and deadlines.'],

    ['analytics', 'Progress Analytics',
      'Monitor your progress and identify subjects that need attention.'],

    ['focus', 'Pomodoro Timer',
      'Improve concentration with focused study sessions and breaks.'],

    ['simulation', 'Exam Simulation',
      'Explore your exam preparation and study readiness.']
  ];

  const steps = [
    ['01', 'Create an account',
      'Register and set up your personal study workspace.'],

    ['02', 'Add your subjects',
      'Organize your subjects, units, topics and priorities.'],

    ['03', 'Plan and track',
      'Generate study plans and monitor your academic progress.']
  ];

  return `
    <div class="landing-page">

      <!-- Navigation -->
      <header class="lp-header">
        <div class="lp-container lp-nav">

          <a href="index.html" class="lp-brand">
            ${brand()}
          </a>

          <nav class="lp-nav-links">
            <a href="#features">Features</a>
            <a href="#demo">Demo</a>
            <a href="#how-it-works">How it works</a>
          </nav>

          <div class="lp-nav-actions">
            ${link('Log in', 'login', 'secondary')}
            ${link('Get started', 'register')}
          </div>

        </div>
      </header>

      <!-- Hero -->
      <section class="lp-hero">
        <div class="lp-container lp-hero-grid">

          <div class="lp-hero-content">

            <span class="lp-hero-badge">
              ${icon('brand')}
              Smart Academic Planning
            </span>

            <h1>
              Study smarter.<br>
              <span>Achieve more.</span>
            </h1>

            <p>
              Your personalized academic workspace for
              planning study sessions, managing subjects,
              staying focused and tracking progress.
            </p>

            <div class="lp-hero-actions">
              ${link('Create account', 'register')}

              <a href="#demo" class="btn secondary">
                Watch demo
              </a>
            </div>

            <div class="lp-hero-note">
              Built for students. Designed for productivity.
            </div>

          </div>

          ${landingWorkspacePreview()}

        </div>
      </section>

      <!-- Features -->
      <section class="lp-section" id="features">
        <div class="lp-container">

          <div class="lp-section-heading">
            <div class="eyebrow">Features</div>
            <h2>Everything you need to study</h2>
            <p class="muted">
              Manage your academic life from one organized workspace.
            </p>
          </div>

          <div class="lp-feature-grid">

            ${features.map(([name, title, description]) => `
              <article class="card lp-feature-card">

                <div class="lp-feature-icon">
                  ${icon(name)}
                </div>

                <h3>${title}</h3>
                <p class="muted">${description}</p>

              </article>
            `).join('')}

          </div>

        </div>
      </section>

      <!-- Demo Video -->
      ${demoSection()}

      <!-- How It Works -->
      <section class="lp-section" id="how-it-works">
        <div class="lp-container">

          <div class="lp-section-heading">
            <div class="eyebrow">Getting started</div>
            <h2>How EduAdapt works</h2>
            <p class="muted">
              Start your academic journey in three simple steps.
            </p>
          </div>

          <div class="lp-steps-grid">

            ${steps.map(([number, title, description]) => `
              <article class="card lp-step-card">

                <span class="lp-step-number">
                  ${number}
                </span>

                <h3>${title}</h3>
                <p class="muted">${description}</p>

              </article>
            `).join('')}

          </div>

        </div>
      </section>

      <!-- Call to Action -->
      <section class="lp-cta">
        <div class="lp-container">

          <h2>Ready to improve your study routine?</h2>

          <p>
            Take control of your academic journey with EduAdapt.
          </p>

          ${link('Create free account', 'register')}

        </div>
      </section>

      <!-- Footer -->
      <footer class="lp-footer">
        <div class="lp-container">

          <div class="lp-footer-content">

            <div>
              ${brand()}
              <p>Smart academic planning for students.</p>
            </div>

            <div class="lp-footer-links">
              <a href="#features">Features</a>
              <a href="#demo">Demo</a>
              <a href="login.html">Log in</a>
              <a href="register.html">Register</a>
            </div>

          </div>

          <div class="lp-footer-bottom">
            © ${new Date().getFullYear()} EduAdapt.
            All rights reserved.
          </div>

        </div>
      </footer>

    </div>
  `;
}

function landingWorkspacePreview() {
  return `
    <div class="lp-preview">

      <div class="lp-preview-window">

        <div class="lp-preview-bar">

          <div class="lp-window-dots">
            <i></i>
            <i></i>
            <i></i>
          </div>

          <span>EduAdapt Workspace</span>

        </div>

        <div class="lp-preview-body">

          <div class="lp-preview-heading">
            <div>
              <div class="eyebrow">Study overview</div>
              <h3>Academic Dashboard</h3>
            </div>

            <span class="badge Low">Overview</span>
          </div>

          <div class="lp-preview-stats">

            <div class="stat">
              ${icon('subjects')}
              <strong>6</strong>
              <span class="small">Subjects</span>
            </div>

            <div class="stat">
              ${icon('planner')}
              <strong>24</strong>
              <span class="small">Topics done</span>
            </div>

            <div class="stat">
              ${icon('clock')}
              <strong>12h</strong>
              <span class="small">Focus time</span>
            </div>

          </div>

          <div class="card lp-preview-plan">

            <div class="section-head">
              <h3>Today's plan</h3>
              ${icon('calendar')}
            </div>

            <div class="row">
              <div>
                <b>Database Systems</b>
                <div class="small">Normalization</div>
              </div>
              <span class="badge Low">45 min</span>
            </div>

            <div class="row">
              <div>
                <b>Web Technology</b>
                <div class="small">JavaScript</div>
              </div>
              <span class="badge Low">60 min</span>
            </div>

            <div class="row">
              <div>
                <b>Mathematics</b>
                <div class="small">Revision</div>
              </div>
              <span class="badge Medium">30 min</span>
            </div>

          </div>

          <div class="card lp-preview-progress">

            <div class="section-head">
              <h3>Subject progress</h3>
              <span class="badge Low">78%</span>
            </div>

            ${progress(78)}

          </div>

        </div>

      </div>

      <p class="lp-preview-caption">
        Illustrative workspace preview
      </p>

    </div>
  `;
}


function demoSection() {
  return `
    <section class="lp-section lp-demo-section" id="demo">

      <div class="lp-container">

        <div class="lp-section-heading">
          <div class="eyebrow">Product walkthrough</div>
          <h2>See EduAdapt in action</h2>

          <p class="muted">
            Watch how EduAdapt helps you plan,
            focus and track your academic progress.
          </p>
        </div>

        <div class="lp-video-wrapper">

          <video
            controls
            playsinline
            preload="metadata"
            poster="assets/eduadapt-demo-cover.png"
          >
            <source
              src="assets/eduadapt-demo.mp4"
              type="video/mp4"
            >

            Your browser does not support video playback.

          </video>

        </div>

      </div>

    </section>
  `;
}