'use client';

import React, { useCallback } from 'react';
import ReactFlow, {
  addEdge,
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
} from 'reactflow';

import 'reactflow/dist/style.css';

const initialNodes = [
  { id: '1', position: { x: 0, y: 0 }, data: { label: 'Coordinator' } },
  { id: '2', position: { x: 0, y: 100 }, data: { label: 'Competitor' } },
  { id: '3', position: { x: 0, y: 200 }, data: { label: 'Inventory' } },
  { id: '4', position: { x: -100, y: 300 }, data: { label: 'Pricing' } },
  { id: '5', position: { x: 100, y: 300 }, data: { label: 'Markdown' } },
  { id: '6', position: { x: 0, y: 400 }, data: { label: 'Reflection & Critique' } },
  { id: '7', position: { x: 0, y: 500 }, data: { label: 'Governance' } },
  { id: '8', position: { x: 0, y: 600 }, data: { label: 'Narrator' } },
];

const initialEdges = [
  { id: 'e1-2', source: '1', target: '2' },
  { id: 'e2-3', source: '2', target: '3' },
  { id: 'e3-4', source: '3', target: '4' },
  { id: 'e3-5', source: '3', target: '5' },
  { id: 'e4-6', source: '4', target: '6' },
  { id: 'e5-6', source: '5', target: '6' },
  { id: 'e6-7', source: '6', target: '7' },
  { id: 'e7-8', source: '7', target: '8' },
];

export default function Home() {
  const [nodes, , onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  const onConnect = useCallback((params) => setEdges((eds) => addEdge(params, eds)), [setEdges]);

  return (
    <div style={{ height: '100vh' }}>
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
      >
        <MiniMap />
        <Controls />
        <Background />
      </ReactFlow>
    </div>
  );
}
