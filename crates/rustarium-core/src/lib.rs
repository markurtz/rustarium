//! Core Python bindings for rustarium.

use pyo3::prelude::*;

pub mod sum;
pub use sum::sum_as_string_internal;

/// Sums two integers and returns the result as a string.
#[pyfunction]
fn sum_as_string(a: usize, b: usize) -> PyResult<String> {
    sum::sum_as_string_internal(a, b)
}

/// A Python module implemented in Rust.
#[pymodule]
fn _rust(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(sum_as_string, m)?)?;
    Ok(())
}
