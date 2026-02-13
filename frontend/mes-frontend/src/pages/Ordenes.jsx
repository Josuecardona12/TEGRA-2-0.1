import { useEffect, useState } from "react";

function Ordenes() {
  const [ordenes, setOrdenes] = useState([]);

  useEffect(() => {
   fetch("http://127.0.0.1:8000/orden/")

   .then((res) => res.json())
      .then((data) => setOrdenes(data));
  }, []);

  return (
    <div>
      <h1>Órdenes de Producción</h1>

      <table border="1">
        <thead>
          <tr>
            <th>ID</th>
            <th>Código</th>
            <th>Producto</th>
            <th>Estado</th>
          </tr>
        </thead>

        <tbody>
          {ordenes.map((orden) => (
            <tr key={orden.id}>
              <td>{orden.id}</td>
              <td>{orden.codigo}</td>
              <td>{orden.producto}</td>
              <td>{orden.estado}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Ordenes;
