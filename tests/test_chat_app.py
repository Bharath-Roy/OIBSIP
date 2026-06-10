def test_chat_home_page_loads(load_module):
    chat_app = load_module("chat_app", "Bharath_Task4_Browser_Chat_Application/app.py")

    client = chat_app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Browser Chat" in response.data
