const fs=require('fs'),assert=require('assert')
let elements={q:{value:37},f:{value:21},r:{value:150},s:{value:430},a:{value:1}}
const document={getElementById:id=>elements[id]??={},querySelectorAll:()=>[],querySelector:()=>({})}
eval(fs.readFileSync('Omega_Lab.html','utf8').split('<script>')[1].split('</script>')[0]+
String.raw`for(let row of fs.readFileSync('response.csv','utf8').trim().split('\n').slice(1)){
 let [key,h,...expected]=row.split(','),args={both:[150,430],coil:[0,390],piezo:[150,0],reference:[140,1200]}[key]
 calc(+h,...args).forEach((x,i)=>assert(Math.abs(x-expected[i])<1e-10))
}
console.log(el('out').innerHTML,'All rows matched')`)
