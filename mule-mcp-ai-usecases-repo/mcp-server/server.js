
const express = require("express");
const app = express();

app.use(express.json());

app.post("/tools/getCustomerInfo",(req,res)=>{
    const id = req.body.customerId;
    res.json({id:id,name:"John Doe",tier:"Gold"});
});

app.post("/tools/getOrderStatus",(req,res)=>{
    res.json({orderId:"ORD1001",status:"Shipped"});
});

app.listen(3000,()=>{
console.log("MCP Server running on port 3000");
});
