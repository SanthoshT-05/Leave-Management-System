// ============================================================
// API SERVICE — corrected to match FastAPI backend
// Base URL: http://localhost:8000  (no /api prefix)
// ============================================================

const BASE_URL = window.API_BASE_URL || 'http://localhost:8000';

// ─── Token helpers ───────────────────────────────────────────
const getToken   = () => localStorage.getItem('access_token');
const setToken   = (t) => localStorage.setItem('access_token', t);
const removeToken = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('user');
};

function authHeaders(isFormData = false) {
  const h = { Authorization: `Bearer ${getToken()}` };
  if (!isFormData) h['Content-Type'] = 'application/json';
  return h;
}

async function handleResponse(res) {
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.message || `Error ${res.status}`);
  return data;
}

// ─── 1. POST /auth/register ──────────────────────────────────
// Schema: UserRegister { employee_id, full_name, email, password }
export async function registerUser({ employeeId, fullName, email, password }) {
  const res = await fetch(`${BASE_URL}/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ employee_id: employeeId, full_name: fullName, email, password }),
  });
  return handleResponse(res);
}

// ─── 2. POST /auth/login ─────────────────────────────────────
// Backend uses OAuth2PasswordRequestForm — must send as form-data with 'username' field
export async function loginUser({ email, password }) {
  const fd = new FormData();
  fd.append('username', email);   // OAuth2 uses 'username', not 'email'
  fd.append('password', password);
  const res = await fetch(`${BASE_URL}/auth/login`, {
    method: 'POST',
    body: fd,
  });
  const data = await handleResponse(res);
  if (data.access_token) setToken(data.access_token);
  return data;
}

// ─── 3. GET /auth/me ─────────────────────────────────────────
// Returns JWT payload: { sub (email), employee_id, role }
export async function getCurrentUser() {
  const res = await fetch(`${BASE_URL}/auth/me`, { headers: authHeaders() });
  return handleResponse(res);
}

// ─── 4. PUT /auth/change-password ────────────────────────────
// Schema: ChangePassword { old_password, new_password }
export async function changePassword({ oldPassword, newPassword }) {
  const res = await fetch(`${BASE_URL}/auth/change-password`, {
    method: 'PUT',
    headers: authHeaders(),
    body: JSON.stringify({ old_password: oldPassword, new_password: newPassword }),
  });
  return handleResponse(res);
}

// ─── 5. PUT /auth/forgot-password ────────────────────────────
// Schema: ForgotPassword { email, new_password }
export async function forgotPassword({ email, newPassword }) {
  const res = await fetch(`${BASE_URL}/auth/forgot-password`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, new_password: newPassword }),
  });
  return handleResponse(res);
}

// ─── 6. POST /auth/logout ────────────────────────────────────
export async function logoutUser() {
  try {
    await fetch(`${BASE_URL}/auth/logout`, { method: 'POST', headers: authHeaders() });
  } finally {
    removeToken();
  }
}

// ─── 7. POST /leave/apply ────────────────────────────────────
// Sends FormData with fields: leave_type, start_date, end_date, reason, document (optional)
export async function applyLeave({ leaveType, startDate, endDate, reason, document }) {
  const fd = new FormData();
  fd.append('leave_type', leaveType);
  fd.append('start_date', startDate);
  fd.append('end_date', endDate);
  fd.append('reason', reason);
  if (document) fd.append('document', document);
  const res = await fetch(`${BASE_URL}/leave/apply`, {
    method: 'POST',
    headers: authHeaders(true),
    body: fd,
  });
  return handleResponse(res);
}

// ─── 8. GET /leave/my-leaves ─────────────────────────────────
// Returns list of LeaveRequest objects with: id, employee_id, leave_type, start_date, end_date, reason, status
export async function getMyLeaves() {
  const res = await fetch(`${BASE_URL}/leave/my-leaves`, { headers: authHeaders() });
  return handleResponse(res);
}

// ─── 9. PUT /leave/update/{leave_id} ─────────────────────────
// Schema: LeaveUpdate { leave_type, start_date, end_date, reason } — JSON body, not FormData
export async function updateLeave(leaveId, { leaveType, startDate, endDate, reason }) {
  const res = await fetch(`${BASE_URL}/leave/update/${leaveId}`, {
    method: 'PUT',
    headers: authHeaders(),
    body: JSON.stringify({ leave_type: leaveType, start_date: startDate, end_date: endDate, reason }),
  });
  return handleResponse(res);
}

// ─── 10. DELETE /leave/delete/{leave_id} ─────────────────────
export async function deleteLeave(leaveId) {
  const res = await fetch(`${BASE_URL}/leave/delete/${leaveId}`, {
    method: 'DELETE',
    headers: authHeaders(),
  });
  return handleResponse(res);
}

// ─── 11. GET /admin/leaves ───────────────────────────────────
// Returns all LeaveRequest objects; filter by status client-side (backend returns all)
export async function getAllLeaves() {
  const res = await fetch(`${BASE_URL}/admin/leaves`, { headers: authHeaders() });
  return handleResponse(res);
}

// ─── 12. PUT /admin/approve/{leave_id} ───────────────────────
export async function approveLeave(leaveId) {
  const res = await fetch(`${BASE_URL}/admin/approve/${leaveId}`, {
    method: 'PUT',
    headers: authHeaders(),
  });
  return handleResponse(res);
}

// ─── 13. PUT /admin/reject/{leave_id} ────────────────────────
export async function rejectLeave(leaveId) {
  const res = await fetch(`${BASE_URL}/admin/reject/${leaveId}`, {
    method: 'PUT',
    headers: authHeaders(),
  });
  return handleResponse(res);
}

// ─── 14. GET /profile/me ─────────────────────────────────────
// Returns full User model: { id, employee_id, full_name, email, role, profile_image, is_active, created_at }
export async function getProfile() {
  const res = await fetch(`${BASE_URL}/profile/me`, { headers: authHeaders() });
  return handleResponse(res);
}

// ─── 15. PUT /profile/update ─────────────────────────────────
// Schema: ProfileUpdate { full_name, email } — only these two fields supported
export async function updateProfile({ fullName, email }) {
  const res = await fetch(`${BASE_URL}/profile/update`, {
    method: 'PUT',
    headers: authHeaders(),
    body: JSON.stringify({ full_name: fullName, email }),
  });
  return handleResponse(res);
}

// ─── 16. POST /profile/upload-avatar ─────────────────────────
export async function uploadAvatar(file) {
  const fd = new FormData();
  fd.append('file', file);
  const res = await fetch(`${BASE_URL}/profile/upload-avatar`, {
    method: 'POST',
    headers: authHeaders(true),
    body: fd,
  });
  return handleResponse(res);
}

// ─── 17. GET /dashboard/employee ─────────────────────────────
// Returns: { total_leaves, approved, rejected, pending }
// NOTE: There is NO /dashboard/admin endpoint in the backend. Admins use this same endpoint.
export async function getEmployeeDashboard() {
  const res = await fetch(`${BASE_URL}/dashboard/employee`, { headers: authHeaders() });
  return handleResponse(res);
}

// ─── Auth guard ───────────────────────────────────────────────
export function isLoggedIn() { return !!getToken(); }
export function getStoredUser() {
  try { return JSON.parse(localStorage.getItem('user')); } catch { return null; }
}
