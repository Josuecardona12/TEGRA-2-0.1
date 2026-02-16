import { useEffect, useState } from "react";
import "./Ordenes.css";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

import {
  DndContext,
  closestCenter,
} from "@dnd-kit/core";

import {
  SortableContext,
  verticalListSortingStrategy,
  useSortable,
} from "@dnd-kit/sortable";

import { CSS } from "@dnd-kit/utilities";

const API_URL = "https://refactored-space-system-4jw4vj4gwv6725x59-8000.app.github.dev";

function Ordenes() {
  const [ordenes, setOrdenes] = useState([]);
  const [vistaKanban, setVistaKanban] = useState(false);
  const [modoOscuro, setModoOscuro] = useState(true);
  const [mostrarModal, setMostrarModal] = useState(false);

  const [formOrden, setFormOrden] = useState({
    codigo: "",
    producto: "",
    area: "Corte",
    responsable: "",
    turno: "Mañana",
    estado: "produccion",
  });

  useEffect(() => {
    obtenerOrdenes();
  }, []);

  const obtenerOrdenes = () => {
    fetch(`${API_URL}/ordenes/`)
      .then(res => res.json())
      .then(data => setOrdenes(Array.isArray(data) ? data : []))
      .catch(() => setOrdenes([]));
  };

  const guardarOrden = (e) => {
    e.preventDefault();
    const ahora = new Date();

    fetch(`${API_URL}/ordenes/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...formOrden,
        fecha: ahora.toISOString(),
        hora: ahora.toLocaleTimeString(),
      }),
    }).then(() => {
      setMostrarModal(false);
      obtenerOrdenes();
    });
  };

  const cambiarEstado = (orden, nuevoEstado) => {
    fetch(`${API_URL}/ordenes/${orden.id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...orden, estado: nuevoEstado }),
    }).then(() => obtenerOrdenes());
  };

  const eliminarOrden = (id) => {
    fetch(`${API_URL}/ordenes/${id}`, { method: "DELETE" })
      .then(() => obtenerOrdenes());
  };

  const dataGrafica = [
    { name: "Producción", cantidad: ordenes.filter(o => o.estado === "produccion").length },
    { name: "Pausado", cantidad: ordenes.filter(o => o.estado === "pausado").length },
    { name: "Completado", cantidad: ordenes.filter(o => o.estado === "completado").length },
    { name: "Logística", cantidad: ordenes.filter(o => o.estado === "logistica").length },
  ];

  function SortableItem({ id, orden }) {
    const { attributes, listeners, setNodeRef, transform, transition } =
      useSortable({ id });

    const style = {
      transform: CSS.Transform.toString(transform),
      transition,
    };

    return (
      <div
        ref={setNodeRef}
        style={style}
        {...attributes}
        {...listeners}
        className="kanban-card"
      >
        <strong>{orden.codigo}</strong>
        <p>{orden.producto}</p>
        <span>{orden.turno}</span>
      </div>
    );
  }

  return (
    <div className={`erp-wrapper ${modoOscuro ? "dark" : "light"}`}>

      <div className="erp-container">

        <div className="header">
          <h1>📊 ERP Producción</h1>
          <div className="header-buttons">
            <button onClick={() => setModoOscuro(!modoOscuro)}>
              {modoOscuro ? "☀ Claro" : "🌙 Oscuro"}
            </button>

            <button onClick={() => setVistaKanban(!vistaKanban)}>
              {vistaKanban ? "Vista Tabla" : "Vista Kanban"}
            </button>

            <button className="btn-principal" onClick={() => setMostrarModal(true)}>
              + Nueva Orden
            </button>
          </div>
        </div>

        <div className="kpis">
          {dataGrafica.map((item, i) => (
            <div key={i} className="card">
              <h3>{item.name}</h3>
              <p>{item.cantidad}</p>
            </div>
          ))}
        </div>

        <div className="grafica-container">
          <ResponsiveContainer width="100%" height={320}>
            <BarChart data={dataGrafica}>
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="cantidad" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {!vistaKanban && (
          <div className="tabla-container">
            <table>
              <thead>
                <tr>
                  <th>Código</th>
                  <th>Producto</th>
                  <th>Área</th>
                  <th>Turno</th>
                  <th>Hora</th>
                  <th>Estado</th>
                  <th></th>
                </tr>
              </thead>
              <tbody>
                {ordenes.map((orden) => (
                  <tr key={orden.id}>
                    <td>{orden.codigo}</td>
                    <td>{orden.producto}</td>
                    <td>{orden.area}</td>
                    <td>{orden.turno}</td>
                    <td>{orden.hora}</td>
                    <td>{orden.estado}</td>
                    <td>
                      <button onClick={() => eliminarOrden(orden.id)}>🗑</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {vistaKanban && (
          <DndContext collisionDetection={closestCenter}>
            <div className="kanban">
              {["produccion", "pausado", "completado", "logistica"].map((estado) => (
                <div key={estado} className="kanban-column">
                  <h3>{estado.toUpperCase()}</h3>

                  <SortableContext
                    items={ordenes
                      .filter(o => o.estado === estado)
                      .map(o => o.id.toString())}
                    strategy={verticalListSortingStrategy}
                  >
                    {ordenes
                      .filter(o => o.estado === estado)
                      .map((orden) => (
                        <SortableItem
                          key={orden.id}
                          id={orden.id.toString()}
                          orden={orden}
                        />
                      ))}
                  </SortableContext>
                </div>
              ))}
            </div>
          </DndContext>
        )}

      </div>
    </div>
  );
}

export default Ordenes;
