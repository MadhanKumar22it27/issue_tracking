// Copyright (c) 2026, Madhan and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Issue", {
// 	refresh(frm) {
//         frappe.realtime.on("issue_updated", function(data){
//             frappe.msgprint("Issue " + data.issue + " updated to " + data.status);
//             console.log(data);
//         });
// 	},
// });
// frappe.realtime.on("issue_updated", function(data){
//     frappe.msgprint("Issue " + data.issue + " updated to " + data.status);
//     console.log(data);
// });
frappe.ui.form.on("Issue", {
    refresh(frm) {
        frappe.msgprint("Issue " + frm.doc.name + " status is " + frm.doc.status);
    },
    category(frm) {
        frappe.msgprint("Category changed");
    }
});