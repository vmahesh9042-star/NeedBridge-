const user = JSON.parse(localStorage.getItem("needbridge_user") || "null");
const notice = document.querySelector("#notice");
if (!getToken() || !user) { location.href = "login.html" }
document.querySelector("#userLabel").textContent = user?.full_name || user?.username || "";
document.querySelector("#roleBadge").textContent = user?.role || "";
document.querySelector("#roleValue").textContent = user?.role || "";
document.querySelector("#logoutBtn").onclick = () => { localStorage.removeItem("needbridge_token"); localStorage.removeItem("needbridge_user"); location.href = "index.html" };
const load = async () => {
    try {
        const [cats, resources, requests] = await Promise.all([apiFetch("/categories/"), apiFetch("/resources/"), apiFetch("/requests/")]);
        const options = cats.map(c => `<option value="${c.id}">${c.name}</option>`).join(""); document.querySelector("#categorySelect").innerHTML = options; document.querySelector("#requestCategory").innerHTML = options;
        document.querySelector("#resourceCount").textContent = resources.length; document.querySelector("#requestCount").textContent = requests.length;
        document.querySelector("#resourceRows").innerHTML = resources.map(r => `<tr><td>${r.title}</td><td>${r.category_name || r.category}</td><td>${r.quantity} ${r.unit}</td><td>${r.location}</td></tr>`).join("") || '<tr><td colspan="4" class="text-secondary">No approved resources available yet.</td></tr>';
        document.querySelector("#requestRows").innerHTML = requests.map(r => `<tr><td>${r.description}</td><td>${r.priority}</td><td><span class="badge text-bg-secondary">${r.status}</span></td></tr>`).join("") || '<tr><td colspan="3" class="text-secondary">No requests yet.</td></tr>';
    } catch (e) { showMessage(notice, e.message, "danger") }
};
document.querySelector("#resourceForm").addEventListener("submit", async e => {
    e.preventDefault();

    const form = e.currentTarget;
    const f = new FormData(form);
    const payload = Object.fromEntries(f.entries());

    payload.category = Number(payload.category);
    payload.quantity = Number(payload.quantity);

    try {
        await apiFetch("/resources/", {
            method: "POST",
            body: JSON.stringify(payload)
        });

        showMessage(notice, "Resource submitted for admin approval.");
        form.reset();
        load();

    } catch (err) {
        showMessage(notice, err.message, "danger");
    }
});


document.querySelector("#requestForm").addEventListener("submit", async e => {
    e.preventDefault();

    const form = e.currentTarget;
    const f = new FormData(form);
    const payload = Object.fromEntries(f.entries());

    payload.category = Number(payload.category);
    payload.quantity = Number(payload.quantity);

    try {
        await apiFetch("/requests/", {
            method: "POST",
            body: JSON.stringify(payload)
        });

        showMessage(notice, "Request submitted successfully.");
        form.reset();
        load();

    } catch (err) {
        showMessage(notice, err.message, "danger");
    }
});

document.querySelector("#refreshBtn").onclick = load;
if (user.role === "requester") document.querySelector("#resourceForm").closest(".panel-card").style.display = "none";
if (!["provider", "volunteer"].includes(user.role)) document.querySelector("#resourceForm").closest(".panel-card").style.display = "none";
load();
