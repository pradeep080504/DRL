const getEmpoloyees = async () =>{
    try {
        const res = await fetch("http://127.0.0.1:8000/api/employees/")
        const data = await res.json()
        console.log(data);
    } catch (error) {
        console.log(error);
        
    }
}
getEmpoloyees()