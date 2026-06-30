import 'dart:convert';
void main() {
  String jsonStr = '{"key": "value"}';
  var decoded = jsonDecode(jsonStr);
  print(decoded['key']);
}
