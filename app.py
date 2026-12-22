from pathlib import Path

import streamlit as st

IMAGE_PATH = Path(__file__).parent / "example_box_image_2.png"
ORIENTATION_IMAGE_PATH = Path(__file__).parent / "box_paper_2.PNG"

st.set_page_config(
    page_title="Wrapping Paper Dimension Calculator",
    page_icon="🎁",
    layout="centered",
)

st.title("Wrapping Paper Dimension Calculator")
st.write(
    "Enter your box dimensions and allowances (in inches) to calculate the "
    "required wrapping paper width and length."
)

if IMAGE_PATH.exists():
    st.image(
        str(IMAGE_PATH),
        caption="Box and wrapping paper dimensions reference",
        width="stretch",
    )

with st.expander("View Formulas"):
    st.latex(r"\text{Paper Width} = L + (2O + 2F)(H \times 0.6)")
    st.latex(r"\text{Paper Length} = 2W + 2H + (H \times 0.6)")
    st.markdown(
        """
        - **L**: Length of the box
        - **W**: Width of the box
        - **H**: Height of the box
        - **O**: Overhang (on 1 end of the box)
        - **F**: Folder flap (on 1 end of the box)
        """
    )

with st.form("wrapping_paper_form"):
    st.subheader("Box Dimensions")
    col1, col2, col3 = st.columns(3)
    with col1:
        length = st.number_input(
            "Length (L)",
            min_value=0.0,
            value=16.0,
            step=0.25,
            format="%.2f",
            help="Length of the box (inches).",
        )
    with col2:
        width = st.number_input(
            "Width (W)",
            min_value=0.0,
            value=11.0,
            step=0.25,
            format="%.2f",
            help="Width of the box (inches).",
        )
    with col3:
        height = st.number_input(
            "Height (H)",
            min_value=0.0,
            value=4.0,
            step=0.25,
            format="%.2f",
            help="Height of the box (inches).",
        )

    st.subheader("Paper Allowances")
    col4, col5 = st.columns(2)
    with col4:
        overhang = st.number_input(
            "Overhang (O)",
            min_value=0.0,
            value=1.0,
            step=0.25,
            format="%.2f",
            help="Overhang on 1 end of the box (inches).",
        )
    with col5:
        flap = st.number_input(
            "Folder Flap (F)",
            min_value=0.0,
            value=1.0,
            step=0.25,
            format="%.2f",
            help="Folder flap on 1 end of the box (inches).",
        )

    submitted = st.form_submit_button("Compute", type="primary", use_container_width=True)

if ORIENTATION_IMAGE_PATH.exists():
    st.image(
        str(ORIENTATION_IMAGE_PATH),
        caption="Box orientation relative to cut wrapping paper",
        width="stretch",
    )

if submitted:
    height_factor = height * 0.6
    end_allowance = (2 * overhang) + (2 * flap)
    paper_width = length + end_allowance * height_factor
    paper_length = (2 * width) + (2 * height) + height_factor

    st.divider()
    st.subheader("Required Paper Dimensions")

    res_col1, res_col2 = st.columns(2)
    with res_col1:
        st.metric(label="Paper Width", value=f'{paper_width:.2f}"')
    with res_col2:
        st.metric(label="Paper Length", value=f'{paper_length:.2f}"')

    st.success(
        f'Required wrapping paper: **{paper_width:g}" wide × {paper_length:g}" long**'
    )

    with st.expander("Calculation Breakdown"):
        st.markdown(
            f"""
            **Paper Width**
            - `L + (2O + 2F)(H × 0.6)`
            - `{length:g} + ([2 × {overhang:g}] + [2 × {flap:g}])({height:g} × 0.6)`
            - `{length:g} + ({2 * overhang:g} + {2 * flap:g})({height_factor:g})`
            - `{length:g} + {end_allowance:g}({height_factor:g})`
            - `{length:g} + {end_allowance * height_factor:g}`
            - **`{paper_width:g}"` wide**

            **Paper Length**
            - `2W + 2H + (H × 0.6)`
            - `2({width:g}) + 2({height:g}) + ({height:g} × 0.6)`
            - `{2 * width:g} + {2 * height:g} + {height_factor:g}`
            - **`{paper_length:g}"` long**
            """
        )
