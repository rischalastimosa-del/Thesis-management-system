document.addEventListener('DOMContentLoaded', () => {
  // Login handler
  const loginForm = document.getElementById('login-form');
  if (loginForm) {
    loginForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const email = loginForm.querySelector('input[name="email"]').value.trim();
      const password = loginForm.querySelector('input[name="password"]').value;
      try {
        const res = await fetch('/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ email, password })
        });
        const data = await res.json();
        if (res.ok && data.token) {
          localStorage.setItem('auth_token', data.token);
          window.location.href = '/dashboard';
        } else {
          alert(data.msg || 'Login failed');
        }
      } catch (err) {
        console.error(err);
        alert('Network error. Check that the Gateway and Auth Service are running.');
      }
    });
  }

  // Register handler
  const registerForm = document.getElementById('register-form');
  if (registerForm) {
    registerForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const first = registerForm.querySelector('input[name="firstname"]').value.trim();
      const last = registerForm.querySelector('input[name="lastname"]').value.trim();
      const name = `${first} ${last}`.trim();
      const email = registerForm.querySelector('input[name="email"]').value.trim();
      const password = registerForm.querySelector('input[name="password"]').value;
      const role = registerForm.querySelector('select[name="role"]').value;
      const courseEl = registerForm.querySelector('select[name="course"]');
      const course = courseEl ? courseEl.value : null;

      try {
        const res = await fetch('/auth/register', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ name, email, password, role, course })
        });
        const data = await res.json();
        if (res.status === 201) {
          alert(data.msg || 'Registration successful. You can now log in.');
          window.location.href = '/';
        } else {
          alert(data.msg || 'Registration failed');
        }
      } catch (err) {
        console.error(err);
        alert('Network error. Check that the Gateway and Auth Service are running.');
      }
    });
  }
});
