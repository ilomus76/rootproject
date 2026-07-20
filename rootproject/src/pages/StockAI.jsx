import Header from "../components/Header";
import AIQuestion from "../components/AIQuestion";
import AIAnswer from "../components/AIAnswer";
import Footer from "../components/Footer";

import { useState } from "react";

function StockAI() {

    const [answer, setAnswer] = useState("");

    function sendQuestion(question){

            fetch(
                "http://127.0.0.1:8000/stock-chat",
                {
                    method:"POST",

                    headers:{
                        "Content-Type":"application/json"
                    },

                    body:JSON.stringify({
                        question:question
                    })
                }
            )
            .then(res=>{

                if(!res.ok){
                    throw new Error("서버 오류");
                }

                return res.json();

            })
            .then(data=>{

                setAnswer(data.answer);

            })
            .catch(error=>{

                console.error(error);

                setAnswer(
                    "FastAPI 서버에 연결할 수 없습니다."
                );

            });

        }

    return (

        <>

            <Header />

            <AIQuestion onSend={sendQuestion}/>

            <AIAnswer answer={answer}/>

            <Footer />

        </>

    );

}

export default StockAI;