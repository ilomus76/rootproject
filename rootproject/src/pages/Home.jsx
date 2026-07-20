import { Link } from "react-router-dom";

function Home() {

    return (

        <div>

            <h1>AI Project</h1>

            <hr/>

            <Link to="/stock-ai">

                📈 Stock AI

            </Link>

        </div>

    );

}

export default Home;