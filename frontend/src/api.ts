import type {Product} from "./types"; const API="http://localhost:8000/api";
export async function getProducts(q=""):Promise<Product[]>{const r=await fetch(`${API}/products${q?`?q=${encodeURIComponent(q)}`:""}`);if(!r.ok)throw Error("load failed");return r.json();}
