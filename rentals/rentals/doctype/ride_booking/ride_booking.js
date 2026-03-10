frappe.ui.form.on("Ride Booking", {
    refresh(frm) {
        frm.trigger("update_amount");
    },

    rate(frm) {
        frm.trigger("update_amount");
    },

    update_amount(frm) {
        let total_distance = 0;

        if (frm.doc.items) {
            frm.doc.items.forEach(function(row) {
                total_distance += parseFloat(row.distance_in_km || 0);
            });
        }

        let rate = parseFloat(frm.doc.rate || 0);
        let amount = rate * total_distance;

        frm.set_value("amount", amount);
    }
});

frappe.ui.form.on("Ride Booking Item", {
    distance_in_km(frm, cdt, cdn) {
        frm.trigger("update_amount");
    },

    items_remove(frm, cdt, cdn) {   // comma added above
        frm.trigger("update_amount");
    }
});