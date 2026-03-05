'use client'

import { useState, useEffect } from 'react'
import { Activity, Cpu, HardDrive, Users, CheckCircle, XCircle, Clock } from 'lucide-react'

interface SystemStats {
  cpu_percent: number
  memory_percent: number
  disk_percent: number
  timestamp: string
}

interface Agent {
  id: number
  name: string
  status: string
  cpu_usage: number
  memory_usage: number
  tasks_completed: number
  tasks_failed: number
  last_heartbeat: string | null
  created_at: string
}

export default function Dashboard() {
  const [systemStats, setSystemStats] = useState<SystemStats | null>(null)
  const [agents, setAgents] = useState<Agent[]>([])
  const [wsConnected, setWsConnected] = useState(false)

  // Fetch system stats
  useEffect(() => {
    const fetchStats = async () => {
      try {
        const res = await fetch('http://localhost:8002/api/system')
        const data = await res.json()
        setSystemStats(data)
      } catch (e) {
        console.error('Failed to fetch system stats')
      }
    }
    fetchStats()
    const interval = setInterval(fetchStats, 5000)
    return () => clearInterval(interval)
  }, [])

  // Fetch agents
  useEffect(() => {
    const fetchAgents = async () => {
      try {
        const res = await fetch('http://localhost:8002/api/agents/')
        const data = await res.json()
        setAgents(data)
      } catch (e) {
        console.error('Failed to fetch agents')
      }
    }
    fetchAgents()
    const interval = setInterval(fetchAgents, 5000)
    return () => clearInterval(interval)
  }, [])

  // WebSocket connection
  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8002/ws')
    ws.onopen = () => setWsConnected(true)
    ws.onclose = () => setWsConnected(false)
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data)
      if (data.type === 'system') {
        setSystemStats(prev => prev ? { ...prev, cpu_percent: data.cpu, memory_percent: data.memory } : null)
      }
    }
    return () => ws.close()
  }, [])

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'running': return 'text-green-400'
      case 'idle': return 'text-yellow-400'
      case 'error': return 'text-red-400'
      default: return 'text-gray-400'
    }
  }

  return (
    <div className="min-h-screen p-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">AI Agent Dashboard</h1>
          <div className="flex items-center gap-2">
            <div className={`w-3 h-3 rounded-full ${wsConnected ? 'bg-green-400' : 'bg-red-400'}`} />
            <span className="text-sm text-gray-400">
              {wsConnected ? 'WebSocket Connected' : 'WebSocket Disconnected'}
            </span>
          </div>
        </div>

        {/* System Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
          <div className="bg-gray-800 rounded-lg p-6">
            <div className="flex items-center gap-3 mb-2">
              <Cpu className="w-5 h-5 text-blue-400" />
              <span className="text-gray-400">CPU Usage</span>
            </div>
            <div className="text-3xl font-bold">{systemStats?.cpu_percent?.toFixed(1) || 0}%</div>
          </div>
          <div className="bg-gray-800 rounded-lg p-6">
            <div className="flex items-center gap-3 mb-2">
              <Activity className="w-5 h-5 text-green-400" />
              <span className="text-gray-400">Memory Usage</span>
            </div>
            <div className="text-3xl font-bold">{systemStats?.memory_percent?.toFixed(1) || 0}%</div>
          </div>
          <div className="bg-gray-800 rounded-lg p-6">
            <div className="flex items-center gap-3 mb-2">
              <HardDrive className="w-5 h-5 text-purple-400" />
              <span className="text-gray-400">Disk Usage</span>
            </div>
            <div className="text-3xl font-bold">{systemStats?.disk_percent?.toFixed(1) || 0}%</div>
          </div>
        </div>

        {/* Agents */}
        <div className="bg-gray-800 rounded-lg p-6">
          <div className="flex items-center gap-3 mb-4">
            <Users className="w-5 h-5 text-yellow-400" />
            <h2 className="text-xl font-semibold">Agents</h2>
          </div>
          
          {agents.length === 0 ? (
            <div className="text-gray-400 text-center py-8">
              No agents registered. Create an agent to get started.
            </div>
          ) : (
            <div className="space-y-4">
              {agents.map((agent) => (
                <div key={agent.id} className="bg-gray-700 rounded-lg p-4 flex justify-between items-center">
                  <div>
                    <div className="font-semibold">{agent.name}</div>
                    <div className="text-sm text-gray-400">
                      Created: {new Date(agent.created_at).toLocaleString()}
                    </div>
                  </div>
                  <div className="flex items-center gap-6">
                    <div className="text-center">
                      <div className="text-sm text-gray-400">CPU</div>
                      <div className="font-mono">{agent.cpu_usage.toFixed(1)}%</div>
                    </div>
                    <div className="text-center">
                      <div className="text-sm text-gray-400">Memory</div>
                      <div className="font-mono">{agent.memory_usage.toFixed(1)}%</div>
                    </div>
                    <div className="text-center">
                      <div className="text-sm text-gray-400">Completed</div>
                      <div className="font-mono text-green-400">{agent.tasks_completed}</div>
                    </div>
                    <div className="text-center">
                      <div className="text-sm text-gray-400">Failed</div>
                      <div className="font-mono text-red-400">{agent.tasks_failed}</div>
                    </div>
                    <div className={`px-3 py-1 rounded-full text-sm ${getStatusColor(agent.status)}`}>
                      {agent.status}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
