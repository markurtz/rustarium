// Copyright 2026 markurtz
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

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
