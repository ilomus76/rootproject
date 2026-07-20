import { Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import StockAI from "./pages/StockAI";

function App() {

    return (

        <Routes>

            <Route
                path="/"
                element={<Home />}
            />

            <Route
                path="/stock-ai"
                element={<StockAI />}
            />

        </Routes>

    );

}

export default App;