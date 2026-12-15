
import streamlit as st
import pandas as pd

from services.trolley_service import (
    get_all_trolleys,
    get_all_parts
)

from services.trolley_management_service import (
    create_part,
    create_trolley,
    update_trolley,
    deactivate_trolley
)


def show_trolley_management_page():

    st.title("Parts & Trolley Management")

    st.caption(
        "Manage parent parts and their associated trolley records."
    )

    # -------------------------------
    # ADD PART
    # -------------------------------

    with st.expander("Add New Part"):

        with st.form("add_part_form"):

            part_name = st.text_input("Part Name")
            part_number = st.text_input("Part Number")

            submitted = st.form_submit_button("Add Part")

            if submitted:

                try:
                    create_part(part_name, part_number)

                    st.success("Part added successfully.")
                    st.rerun()

                except Exception as e:
                    st.error(str(e))

    # -------------------------------
    # ADD TROLLEY
    # -------------------------------

    parts = get_all_parts()

    with st.expander("Add New Trolley"):

        if not parts:

            st.warning("Create a part before adding a trolley.")

        else:

            part_options = {
                f"{p['part_name']} ({p['part_number'] or 'No Part Number'})":
                p["part_id"]
                for p in parts
            }

            with st.form("add_trolley_form"):

                selected_part = st.selectbox(
                    "Select Parent Part",
                    list(part_options.keys())
                )

                serial = st.text_input("Trolley Serial Number")

                responsibility = st.text_input(
                    "Responsible Person / Team"
                )

                remark = st.text_area("Remark")

                frequency = st.number_input(
                    "PM Frequency (Months)",
                    min_value=1,
                    max_value=60,
                    value=3
                )

                next_due = st.date_input("Next PM Due Date")

                submitted = st.form_submit_button("Add Trolley")

                if submitted:

                    try:

                        create_trolley(
                            part_id=part_options[selected_part],
                            trolley_serial_no=serial,
                            responsibility=responsibility,
                            remark=remark,
                            frequency_months=int(frequency),
                            next_pm_due=next_due
                        )

                        st.success("Trolley added successfully.")
                        st.rerun()

                    except Exception as e:
                        st.error(str(e))

    st.divider()

    # -------------------------------
    # TROLLEY REGISTER
    # -------------------------------

    st.subheader("Trolley Register")

    include_inactive = st.checkbox(
        "Show inactive trolleys"
    )

    records = get_all_trolleys(
        include_inactive=include_inactive
    )
    st.write("Records fetched:", len(records))
    st.write("Sample record:", records[0] if records else "No records")

    if not records:

        st.info("No trolley records found.")

        return

    df = pd.DataFrame(records)

    display_columns = [
        "part_name",
        "part_number",
        "trolley_serial_no",
        "responsibility",
        "frequency_months",
        "last_pm_done",
        "next_pm_due",
        "remark",
        "is_active"
    ]

    display_columns = [
        c for c in display_columns if c in df.columns
    ]

    st.dataframe(
        df[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -------------------------------
    # EDIT TROLLEY
    # -------------------------------

    st.subheader("Edit Trolley Details")

    trolley_options = {
        f"{r['trolley_serial_no']} — {r['part_name']}":
        r
        for r in records
    }

    selected = st.selectbox(
        "Select Trolley",
        list(trolley_options.keys())
    )

    trolley = trolley_options[selected]

    with st.form("edit_trolley_form"):

        responsibility = st.text_input(
            "Responsibility",
            value=trolley.get("responsibility") or ""
        )

        remark = st.text_area(
            "Remark",
            value=trolley.get("remark") or ""
        )

        frequency = st.number_input(
            "PM Frequency (Months)",
            min_value=1,
            max_value=60,
            value=int(trolley.get("frequency_months") or 3)
        )

        save = st.form_submit_button("Save Changes")

        if save:

            try:

                update_trolley(
                    trolley_id=trolley["trolley_id"],
                    responsibility=responsibility,
                    remark=remark,
                    frequency_months=int(frequency)
                )

                st.success("Trolley details updated.")
                st.rerun()

            except Exception as e:
                st.error(str(e))

    # -------------------------------
    # DEACTIVATE TROLLEY
    # -------------------------------

    if trolley["is_active"]:

        st.warning(
            "Deactivating a trolley removes it from active PM tracking. "
            "Its maintenance history is retained."
        )

        if st.button("Deactivate Selected Trolley"):

            try:

                deactivate_trolley(
                    trolley["trolley_id"]
                )

                st.success("Trolley deactivated.")
                st.rerun()

            except Exception as e:
                st.error(str(e))
