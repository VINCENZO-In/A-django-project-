import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def crypto_api(request):
    url = "https://api.coinpaprika.com/v1/tickers"
    response = requests.get(url)

    if response.status_code == 200:
        coins = response.json()[:10]  # top 10 coins
    else:
        coins = []

    data = []
    for coin in coins:
        data.append({
            "name": coin["name"],
            "symbol": coin["symbol"],
            "price": round(coin["quotes"]["USD"]["price"], 2),
            "percent_change_24h": round(coin["quotes"]["USD"]["percent_change_24h"], 2),
             "logo": f"https://static.coinpaprika.com/coin/{coin['id']}/logo.png"
        })

    return Response({"coins": data})
