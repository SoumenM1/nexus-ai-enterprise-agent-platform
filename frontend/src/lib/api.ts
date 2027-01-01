const API=process.env.NEXT_PUBLIC_API_URL||'http://localhost:8000/api/v1';
export function token(){if(typeof window==='undefined')return '';return localStorage.getItem('nexus_token')||''}
export function saveToken(t:string){localStorage.setItem('nexus_token',t)}
export function clearToken(){localStorage.removeItem('nexus_token')}
export async function request(path:string,init:RequestInit={}){const headers=new Headers(init.headers);if(token())headers.set('Authorization',`Bearer ${token()}`);if(!(init.body instanceof FormData))headers.set('Content-Type','application/json');const res=await fetch(`${API}${path}`,{...init,headers});if(!res.ok){const data=await res.json().catch(()=>({detail:res.statusText}));if(res.status===401&&typeof window!=='undefined'){clearToken();window.location.href='/login'}throw new Error(data.detail||'Request failed')}return res.json()}
