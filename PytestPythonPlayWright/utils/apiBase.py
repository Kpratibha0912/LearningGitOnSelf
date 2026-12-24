from playwright.sync_api import Playwright

ordersPayload = {"orders":[{"country":"India","productOrderedId":"6960eae1c941646b7a8b3ed3"}]}

class WebAPIBase:
    def get_token(self, playwright: Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com/client")
        response_received = api_request_context.post(url="api/ecom/auth/login", data={"userEmail":"rahulshetty@gmail.com","userPassword":"Iamking@000"})

    #     Validate that the login was successful by checking the status code 200 ok
        assert response_received.ok #if this is true then the login was successful, if not, the test will fail
        response_payload = response_received.json()
        # print(response_payload)
        return response_payload["token"] #This will return the token from the response payload which we can use in the create_order function

    def create_order(self, playwright: Playwright):
        token = self.get_token(playwright) #for calling the function from same class "self" must be used
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response_received = api_request_context.post(url="/api/ecom/order/create-order", data=ordersPayload,headers= {"Authorization": token, "Content-Type": "application/json"})
#  The token will be generated while logging in. So, we create another function to fetch the token while logging in
        response_body = response_received.json()
        order_id = response_body["orders"][0]
        return order_id
