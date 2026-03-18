# app.py
import streamlit as st
import pandas as pd
from creation.array_creation import array, zeros, ones, eye
from stats.stats import mean, var, std
from exceptions.errors import DimensionMismatchError, InvalidShapeError, NonNumericDataError

st.set_page_config(page_title="Mini NumPy", layout="wide")
st.title("Mini NumPy Interactive Playground 🟢")
st.write("Create arrays, perform operations, and view statistics interactively!")

def array_to_dataframe(ndarray_obj):
    """Convert ndarray to pandas DataFrame for UI-friendly display"""
    if len(ndarray_obj.shape) == 1:
        return pd.DataFrame([ndarray_obj.data])
    elif len(ndarray_obj.shape) == 2:
        rows, cols = ndarray_obj.shape
        data_2d = [ndarray_obj.data[i*cols:(i+1)*cols] for i in range(rows)]
        return pd.DataFrame(data_2d)
    else:
        return pd.DataFrame([ndarray_obj.data])  # fallback for higher dims

# --- 1️⃣ Array Creation ---
st.header("1️⃣ Create an Array")
array_type = st.selectbox("Select array type:", ["From list", "Zeros", "Ones", "Identity (eye)"])
user_array = None

try:
    if array_type == "From list":
        rows = st.number_input("Rows", min_value=1, value=2, key="create_rows")
        cols = st.number_input("Columns", min_value=1, value=3, key="create_cols")
        st.write("Edit the table below to create your array:")
        default_data = [[0.0 for _ in range(cols)] for _ in range(rows)]
        df = pd.DataFrame(default_data)
        edited_df = st.data_editor(df, num_rows="fixed", key="array_input")
        data = edited_df.values.tolist()
        user_array = array(data)

    elif array_type == "Zeros":
        rows = st.number_input("Rows", min_value=1, value=2)
        cols = st.number_input("Columns", min_value=1, value=3)
        user_array = zeros((rows, cols))

    elif array_type == "Ones":
        rows = st.number_input("Rows", min_value=1, value=2)
        cols = st.number_input("Columns", min_value=1, value=3)
        user_array = ones((rows, cols))

    elif array_type == "Identity (eye)":
        m = st.number_input("Rows (m)", min_value=1, value=3)
        n = st.number_input("Columns (n)", min_value=1, value=3)
        k = st.number_input("Diagonal offset (k)", value=0)
        user_array = eye(m, n, k)

    if user_array:
        st.subheader("Array Created:")
        st.dataframe(array_to_dataframe(user_array))

        # --- 2️⃣ Statistics ---
        st.header("2️⃣ Statistics")
        st.metric("Mean", mean(user_array))
        st.metric("Variance", var(user_array))
        st.metric("Standard Deviation", std(user_array))

        # --- 3️⃣ Arithmetic Operations ---
        st.header("3️⃣ Arithmetic Operations")
        operation_type = st.radio("Operate with:", ["Scalar", "Another Array"])

        if operation_type == "Scalar":
            scalar = st.number_input("Enter a scalar:", value=2.0)
            st.subheader("Results:")
            st.write("Addition:")
            st.dataframe(array_to_dataframe(user_array + scalar))
            st.write("Subtraction:")
            st.dataframe(array_to_dataframe(user_array - scalar))
            st.write("Multiplication:")
            st.dataframe(array_to_dataframe(user_array * scalar))
            st.write("Power:")
            st.dataframe(array_to_dataframe(user_array ** scalar))

        elif operation_type == "Another Array":
            st.write("Create second array:")
            rows2 = st.number_input("Rows", min_value=1, value=2, key="op_rows")
            cols2 = st.number_input("Columns", min_value=1, value=3, key="op_cols")
            st.write("Edit the table below to create your second array:")
            default_data2 = [[0.0 for _ in range(cols2)] for _ in range(rows2)]
            df2 = pd.DataFrame(default_data2)
            edited_df2 = st.data_editor(df2, num_rows="fixed", key="array_input2")
            second_data = edited_df2.values.tolist()
            second_array = array(second_data)

            st.subheader("Results:")
            st.write("Addition:")
            st.dataframe(array_to_dataframe(user_array + second_array))
            st.write("Subtraction:")
            st.dataframe(array_to_dataframe(user_array - second_array))
            st.write("Multiplication:")
            st.dataframe(array_to_dataframe(user_array * second_array))
            st.write("Power:")
            st.dataframe(array_to_dataframe(user_array ** second_array))

except (InvalidShapeError, DimensionMismatchError, NonNumericDataError, ValueError) as e:
    st.error(f"Error: {e}")

# --- 4️⃣ Info on Validation ---
st.header("4️⃣ Validation & Error Handling")
st.info(
    """
Mini NumPy uses **Pydantic validation** to ensure arrays have consistent shapes and numeric data.
Custom exceptions like `InvalidShapeError`, `DimensionMismatchError`, and `NonNumericDataError` make errors clear and safe to debug.
Try entering a ragged array or invalid data above to see it in action!
"""
)

st.success("Interactive Mini NumPy playground ready! 🎨📊")