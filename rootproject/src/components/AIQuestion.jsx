import { useState } from "react";

function AIQuestion({ onSend }) {

    const [question, setQuestion] = useState("");

    return (

        <div>

            <h3>AI 질문</h3>

            <textarea

                rows="5"

                value={question}

                onChange={(e)=>setQuestion(e.target.value)}

            />

            <br/>

            <button

                onClick={()=>{

                    onSend(question);

                    setQuestion("");

                }}

            >

                질문하기

            </button>

        </div>

    );

}

export default AIQuestion;