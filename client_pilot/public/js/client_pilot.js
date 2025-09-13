const get_app_list = ()=>{
    
}



function showAppExplorer() {
    // Example app list (replace with your API call)
    var apps = [
        {
            name: "erpnext",
            title: "ERPNext",
            description: "Fully featured ERP system for your business",
            icon: "https://frappe.io/files/erpnext-icon.png"
        },
        {
            name: "hrms",
            title: "HRMS",
            description: "Human Resource Management for Frappe",
            icon: "https://frappe.io/files/hrms-icon.png"
        },
        {
            name: "pos",
            title: "POS",
            description: "Point of Sale system for retail and restaurants",
            icon: "https://frappe.io/files/pos-icon.png"
        }
    ];

    // Build cards
    var cardsHtml = `<div class="app-card-list">`;
    apps.forEach(app => {
        cardsHtml += `
        <div class="app-card">
            <div class="app-card-header">
                <img src="${app.icon}" alt="${app.title}" class="app-card-icon">
                <h4 class="app-card-title">${app.title}</h4>
            </div>
            <p class="app-card-desc">${app.description}</p>
            <button class="btn btn-primary install-btn" data-app="${app.name}">Install Now</button>
        </div>`;
    });
    cardsHtml += `</div>`;

    // Show in Frappe modal
    frappe.msgprint({
        title: __('App Explorer'),
        message: cardsHtml,
        wide: true
    });

    // Bind install button events
    $(document).off("click", ".install-btn").on("click", ".install-btn", function () {
        var appName = $(this).data("app");
        frappe.call({
            method: "client_pilot.api.install_app",
            args: { app_name: appName },
            callback: function (r) {
                frappe.msgprint(r.message || "Installation triggered");
            }
        });
    });
}












$(document).ready(function () {
    // Find the notifications nav item
    var notifItem = document.querySelector('.nav-item.dropdown-notifications');

    if (notifItem) {
        // Create a new list item
        let appBtnItem = document.createElement('li');
        appBtnItem.className = 'nav-item';

        // Inner HTML for the button
        appBtnItem.innerHTML = `
         <button class="btn-reset nav-link text-muted" id="app-explorer-btn" title="App Explorer">
         🧩
         </button>
     `;

        // Insert before notifications item
        notifItem.parentNode.insertBefore(appBtnItem, notifItem);

        // Click handler for opening your modal
        document.getElementById("app-explorer-btn").addEventListener("click", function () {
            showAppExplorer(); // This calls your modal-opening function
        });
    }
})


