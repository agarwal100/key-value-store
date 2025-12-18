import unittest
from importlib import import_module

# Import from hyphenated filename
key_value_store = import_module("key-value-store")
TemporalKeyValueStore = key_value_store.TemporalKeyValueStore


class TestTemporalKeyValueStore(unittest.TestCase):
    
    def setUp(self):
        self.store = TemporalKeyValueStore()
    
    def test_set_and_get_exact_timestamp(self):
        self.store.set("a", 4, "value1")
        self.assertEqual(self.store.get("a", 4), "value1")
    
    def test_get_after_timestamp(self):
        self.store.set("a", 4, "value1")
        self.assertEqual(self.store.get("a", 5), "value1")
        self.assertEqual(self.store.get("a", 100), "value1")
    
    def test_get_before_timestamp_returns_none(self):
        self.store.set("a", 4, "value1")
        self.assertIsNone(self.store.get("a", 3))
        self.assertIsNone(self.store.get("a", 0))
    
    def test_get_nonexistent_key(self):
        self.assertIsNone(self.store.get("nonexistent", 10))
    
    def test_multiple_timestamps_same_key(self):
        self.store.set("a", 4, "value1")
        self.store.set("a", 10, "value2")
        self.store.set("a", 20, "value3")
        
        self.assertIsNone(self.store.get("a", 3))
        self.assertEqual(self.store.get("a", 4), "value1")
        self.assertEqual(self.store.get("a", 7), "value1")
        self.assertEqual(self.store.get("a", 10), "value2")
        self.assertEqual(self.store.get("a", 15), "value2")
        self.assertEqual(self.store.get("a", 20), "value3")
        self.assertEqual(self.store.get("a", 100), "value3")
    
    def test_overwrite_same_timestamp(self):
        self.store.set("a", 5, "original")
        self.store.set("a", 5, "updated")
        self.assertEqual(self.store.get("a", 5), "updated")
    
    def test_delete_key(self):
        self.store.set("a", 4, "value1")
        self.store.delete("a", 10)
        
        self.assertEqual(self.store.get("a", 5), "value1")
        self.assertIsNone(self.store.get("a", 10))
        self.assertIsNone(self.store.get("a", 15))
    
    def test_delete_then_set_again(self):
        self.store.set("a", 4, "value1")
        self.store.delete("a", 10)
        self.store.set("a", 20, "value2")
        
        self.assertEqual(self.store.get("a", 5), "value1")
        self.assertIsNone(self.store.get("a", 15))
        self.assertEqual(self.store.get("a", 20), "value2")
        self.assertEqual(self.store.get("a", 25), "value2")
    
    def test_multiple_keys(self):
        self.store.set("a", 1, "a_value")
        self.store.set("b", 2, "b_value")
        self.store.set("c", 3, "c_value")
        
        self.assertEqual(self.store.get("a", 5), "a_value")
        self.assertEqual(self.store.get("b", 5), "b_value")
        self.assertEqual(self.store.get("c", 5), "c_value")
        self.assertIsNone(self.store.get("a", 0))
    
    def test_insert_out_of_order(self):
        self.store.set("a", 10, "value2")
        self.store.set("a", 5, "value1")
        self.store.set("a", 15, "value3")
        
        self.assertEqual(self.store.get("a", 5), "value1")
        self.assertEqual(self.store.get("a", 7), "value1")
        self.assertEqual(self.store.get("a", 10), "value2")
        self.assertEqual(self.store.get("a", 12), "value2")
        self.assertEqual(self.store.get("a", 15), "value3")
    
    def test_different_value_types(self):
        self.store.set("int_key", 1, 42)
        self.store.set("list_key", 1, [1, 2, 3])
        self.store.set("dict_key", 1, {"nested": "value"})
        
        self.assertEqual(self.store.get("int_key", 1), 42)
        self.assertEqual(self.store.get("list_key", 1), [1, 2, 3])
        self.assertEqual(self.store.get("dict_key", 1), {"nested": "value"})
    
    def test_delete_nonexistent_key(self):
        self.store.delete("nonexistent", 5)
        self.assertIsNone(self.store.get("nonexistent", 10))


if __name__ == "__main__":
    unittest.main()
