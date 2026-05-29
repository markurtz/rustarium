use rustarium_core::sum_as_string_internal;

#[test]
fn test_integration_sum() {
    let result = sum_as_string_internal(10, 20).unwrap();
    assert_eq!(result, "30");
}
