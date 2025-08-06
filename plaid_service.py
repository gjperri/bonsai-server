import os
import plaid
from plaid.api import plaid_api
from plaid.model.link_token_create_request import LinkTokenCreateRequest, User
from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
from plaid.model.investments_holdings_get_request import InvestmentsHoldingsGetRequest
from dotenv import load_dotenv

load_dotenv()

configuration = plaid.Configuration(
    host=plaid.Environment.Sandbox,
    api_key={
        'clientId': os.getenv('PLAID_CLIENT_ID'),
        'secret': os.getenv('PLAID_SECRET'),
    }
)

client = plaid_api.PlaidApi(plaid.ApiClient(configuration))

ACCESS_TOKEN = None  # Use database later

def create_link_token():
    request = LinkTokenCreateRequest(
        products=["investments"],
        client_name="Investment Dashboard",
        country_codes=["US"],
        language="en",
        user=User(client_user_id="unique-user-id")
    )
    response = client.link_token_create(request)
    return {"link_token": response.link_token}

def exchange_public_token(public_token: str):
    global ACCESS_TOKEN
    request = ItemPublicTokenExchangeRequest(public_token=public_token)
    response = client.item_public_token_exchange(request)
    ACCESS_TOKEN = response.access_token
    return {"access_token": ACCESS_TOKEN}

def get_holdings():
    request = InvestmentsHoldingsGetRequest(access_token=ACCESS_TOKEN)
    response = client.investments_holdings_get(request)
    return response.to_dict()
