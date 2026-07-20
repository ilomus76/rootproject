from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()



# ---------------------------------
# 1. 실제 주가 조회 함수
# ---------------------------------

def get_current_stock_price(company_name):

    import yfinance as yf


    company_map = {

        "하이닉스":"000660.KS",
        "sk하이닉스":"000660.KS",
        "sk hynix":"000660.KS",

        "삼성전자":"005930.KS",
        "samsung":"005930.KS",

    }


    if company_name.lower() in company_map:

        ticker = company_map[
            company_name.lower()
        ]

    else:

        from yfinance import Search

        search = Search(company_name)

        if len(search.quotes)>0:
            ticker = search.quotes[0]["symbol"]

        else:
            return "종목을 찾을 수 없습니다."



    stock = yf.Ticker(ticker)

    info = stock.info


    price = info.get(
        "regularMarketPrice"
    )


    return price



# ---------------------------------
# 2. OpenAI Function 명세
# ---------------------------------

tools = [

    {
        "type":"function",

        "name":"get_current_stock_price",

        "description":
        "회사명을 받아 현재 주식 가격을 조회한다.",


        "parameters":
        {
            "type":"object",

            "properties":
            {
                "company_name":
                {
                    "type":"string",

                    "description":
                    "주가를 알고 싶은 회사명"
                }
            },

            "required":
            [
                "company_name"
            ],

            "additionalProperties":False
        },

        "strict":True
    }

]



# ---------------------------------
# 3. FastAPI에서 호출하는 AI 함수
# ---------------------------------

def ask_stock_ai(question):


    response = client.responses.create(

        model="gpt-4o-mini",

        input=question,

        tools=tools,

        tool_choice="auto",

        instructions="""

        너는 주식 전문가이다.
        회사 주가 질문이면
        반드시 get_current_stock_price
        함수를 사용한다.

        답변은 한국어 100자 이내.
        너는 주식 데이터 조회 AI이다.

        규칙:
        1. 사용자가 회사명 + 주가 + 가격 + 현재가 + 시세를 질문하면
        반드시 get_current_stock_price 함수를 호출한다.
        2. 절대로 주가를 추측하지 않는다.
        3. 함수 결과를 받은 후에만 답변한다.
        4. 한국어 100자 이내로 답변한다.

        """
    )



    function_calls = [

        item

        for item in response.output

        if item.type=="function_call"

    ]



    if function_calls:


        call = function_calls[0]


        args = json.loads(
            call.arguments
        )


        stock_price = get_current_stock_price(
            args["company_name"]
        )


        second_response = client.responses.create(

            model="gpt-4o-mini",

            previous_response_id=response.id,

            input=[

                {
                    "type":"function_call_output",

                    "call_id":
                    call.call_id,

                    "output":
                    json.dumps(stock_price)
                }

            ]
        )


        return second_response.output_text



    else:

        return response.output_text