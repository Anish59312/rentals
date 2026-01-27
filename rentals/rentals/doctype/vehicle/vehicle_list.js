frappe.listview_settings["Vehicle"] = {
	hide_name_column: true,
    // uncomment to format color column
	// formatters: {
	//     color(value, df, doc) {
	//         if (!value) return ""
	//         console.log("##########",value, df, doc)
	//         return `
	//             <span
	//                 class="pill"
	//                 style="background-color: ${value}; color: var(--text-dark); font-weight: 500"
	//             >
	//             ${value}
	//             </span>
	//         `
    //     }
	// }
};
