import unittest

from fastapi.testclient import TestClient

from main import app


class GreetingAPITests(unittest.TestCase):
    def setUp(self):
        self.client = self.enterContext(TestClient(app))

    def test_valid_request_and_default_query(self):
        response = self.client.post("/greetings/Ada", json={"greeting": "Hello"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Hello, Ada!"})

    def test_query_changes_output(self):
        for value, expected in [("true", "HELLO, ADA!"), ("false", "Hello, Ada!")]:
            with self.subTest(uppercase=value):
                response = self.client.post(
                    "/greetings/Ada", params={"uppercase": value}, json={"greeting": "Hello"}
                )
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json(), {"message": expected})

    def test_invalid_body(self):
        for body in [{}, {"greeting": ""}, {"greeting": "x" * 41}, {"greeting": 123}]:
            with self.subTest(body=body):
                response = self.client.post("/greetings/Ada", json=body)
                self.assertEqual(response.status_code, 422)
                self.assertEqual(response.json()["detail"][0]["loc"], ["body", "greeting"])

    def test_invalid_query(self):
        response = self.client.post(
            "/greetings/Ada?uppercase=maybe", json={"greeting": "Hello"}
        )
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["detail"][0]["loc"], ["query", "uppercase"])

    def test_path_length_boundary(self):
        for length, status in [(50, 200), (51, 422)]:
            with self.subTest(length=length):
                response = self.client.post(
                    f"/greetings/{'A' * length}", json={"greeting": "Hello"}
                )
                self.assertEqual(response.status_code, status)
                if status == 422:
                    self.assertEqual(response.json()["detail"][0]["loc"], ["path", "name"])

    def test_body_upper_boundary(self):
        response = self.client.post("/greetings/Ada", json={"greeting": "x" * 40})
        self.assertEqual(response.status_code, 200)

    def test_method_and_unknown_route(self):
        self.assertEqual(self.client.get("/greetings/Ada").status_code, 405)
        self.assertEqual(self.client.get("/missing").status_code, 404)

    def test_documented_contract(self):
        response = self.client.get("/openapi.json")
        self.assertEqual(response.status_code, 200)
        schema = response.json()
        operation = schema["paths"]["/greetings/{name}"]["post"]
        self.assertTrue(operation["requestBody"]["required"])
        self.assertEqual(
            {(p["name"], p["in"]) for p in operation["parameters"]},
            {("name", "path"), ("uppercase", "query")},
        )
        self.assertEqual(
            operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"],
            "#/components/schemas/GreetingResponse",
        )
        self.assertEqual(self.client.get("/docs").status_code, 200)


if __name__ == "__main__":
    unittest.main()
