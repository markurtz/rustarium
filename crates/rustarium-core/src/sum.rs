//! Example module implementing sum logic and unit tests.

use pyo3::prelude::*;

/// Sums two integers and returns the result as a string.
pub fn sum_as_string_internal(a: usize, b: usize) -> PyResult<String> {
    Ok((a + b).to_string())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_sum_as_string_internal() {
        let res = sum_as_string_internal(3, 4).unwrap();
        assert_eq!(res, "7");
    }
}
