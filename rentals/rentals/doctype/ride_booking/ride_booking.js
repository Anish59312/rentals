// Copyright (c) 2026, ANISH and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Booking", {  
    reduce_rate(frm){
        frm.set_value('rate', frm.doc.rate - 10)
    },

    add_rate(frm){
        frm.set_value('rate', frm.doc.rate + 10)
    },

    rate(frm){
        frm.trigger('update_total_amount')
    },

    update_total_amount(frm){
        total_distance = 0
        data = frm.doc.data
        for(let item of data) {
            total_distance += item.distance
        }
        total_amount = total_distance * frm.doc.rate
        

        frm.set_value('total_amount', total_amount) 
    },
});

frappe.ui.form.on("Ride Booking Item", {
    distance(frm, cdt, cdn){
        frm.trigger('update_total_amount')
    },
    data_remove(frm){
        frm.trigger('update_total_amount')
    },
    data_add(frm){
        frm.trigger('update_total_amount')
    },
})