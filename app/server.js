const http = require("http")

const PORT = 8121

const server = http.createServer((req,res) =>{
    res.writeHead(200, {"Content-Type":"application/json"});
    res.end(JSON.stringify({"Status":"Healthy"}))
});

server.listen(PORT);
console.log("Running on Port: " + String(PORT));
