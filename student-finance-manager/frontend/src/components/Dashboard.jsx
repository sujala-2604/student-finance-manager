import React, {useEffect, useState} from "react";
import { PieChart, Pie, Tooltip, Cell, LineChart, Line, XAxis, YAxis, CartesianGrid } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#AA336A'];

export default function Dashboard(){
    const [expenses, setExpenses] = useState([]);
    const [prediction, setPrediction] = useState(0);

    useEffect(()=> {
        fetch('/api/expenses')
          .then(r=>r.json())
          .then(setExpenses)
          .catch(()=> setExpenses([]));

        fetch('/api/predict')
          .then(r=>r.json())
          .then(d=> setPrediction(d.next_month_prediction))
          .catch(()=> setPrediction(0));
    },[]);

    const byCategory = {};
    expenses.forEach(e=>{
        byCategory[e.category] = (byCategory[e.category]||0) + e.amount;
    });
    const pieData = Object.entries(byCategory).map(([k,v])=> ({name:k, amount: v}));

    const lineData = expenses.slice(0,20).map((e,idx)=> ({name: idx+1, amount: e.amount}));

    return (
        <div>
            <h2>Analytics Dashboard</h2>
            <div style={{display:'flex', gap:40, alignItems:'flex-start'}}>
                <div>
                    <h3>Spending by Category</h3>
                    <PieChart width={300} height={250}>
                        <Pie data={pieData} dataKey="amount" outerRadius={80} fill="#8884d8" label />
                        <Tooltip />
                    </PieChart>
                </div>
                <div>
                    <h3>Recent Expenses</h3>
                    <LineChart width={400} height={250} data={lineData}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="name" />
                        <YAxis />
                        <Tooltip />
                        <Line type="monotone" dataKey="amount" stroke="#8884d8" />
                    </LineChart>
                    <p><strong>Next month prediction:</strong> ₹{prediction}</p>
                </div>
            </div>
        </div>
    );
}
