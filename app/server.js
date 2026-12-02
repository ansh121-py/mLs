const http = require("http");
const { get } = require("https");
const { runInNewContext } = require("vm");

const PORT = 8121

const server = http.createServer(async (req,res) =>{

    // Function to get all the important info from the request
    const getRequest = (req) => {
        const url = new URL(req.url, `https://${req.headers.host}`);

        return{
            method : req.method,
            path : url.pathname
        };
    };

    // Send the Request
    res.writeHead(200, {
        "Content-Type":"application/json",
        "cache-control":"no-store, no-cache, must-revalidate, proxy-revalidate"
    });
    res.end(JSON.stringify({
        "status":res.statusCode,
        "health":"Healthy",
        "method":getRequest(req)["method"],
        "path":getRequest(req)["path"]
    }));
});

server.listen(PORT);
console.log("Running on Port: " + String(PORT));
