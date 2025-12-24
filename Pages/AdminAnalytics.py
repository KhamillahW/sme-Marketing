import React from "react";
import { base44 } from "@/api/base44Client";
import { useQuery } from "@tanstack/react-query";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { 
  BarChart3, 
  Download,
  Building2,
  Target,
  TrendingUp,
  Users,
  FileText
} from "lucide-react";
import { 
  BarChart, Bar, LineChart, Line, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend, AreaChart, Area
} from "recharts";
import StatCard from "../components/dashboard/StatCard";

const COLORS = ['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b', '#ef4444', '#ec4899', '#06b6d4', '#84cc16'];

export default function AdminAnalytics() {
  const { data: businesses = [], isLoading: businessLoading } = useQuery({
    queryKey: ['all-businesses'],
    queryFn: () => base44.entities.SMEBusiness.list(),
  });

  const { data: campaigns = [] } = useQuery({
    queryKey: ['all-campaigns'],
    queryFn: () => base44.entities.Campaign.list(),
  });

  const { data: recommendations = [] } = useQuery({
    queryKey: ['all-recommendations'],
    queryFn: () => base44.entities.Recommendation.list(),
  });

  const { data: feedbacks = [] } = useQuery({
    queryKey: ['all-feedbacks'],
    queryFn: () => base44.entities.SystemFeedback.list(),
  });

  const { data: contents = [] } = useQuery({
    queryKey: ['all-contents'],
    queryFn: () => base44.entities.MarketingContent.list(),
  });

  const { data: interactions = [] } = useQuery({
    queryKey: ['all-interactions'],
    queryFn: () => base44.entities.CustomerInteraction.list(),
  });

  // Calculate metrics
  const totalImpressions = campaigns.reduce((sum, c) => sum + (c.impressions || 0), 0);
  const totalConversions = campaigns.reduce((sum, c) => sum + (c.conversions || 0), 0);
  const totalRevenue = campaigns.reduce((sum, c) => sum + (c.revenue_generated || 0), 0);
  const recUsageRate = recommendations.length > 0 
    ? ((recommendations.filter(r => r.status === 'used').length / recommendations.length) * 100).toFixed(1) 
    : 0;
  const avgSatisfaction = feedbacks.length > 0
    ? (feedbacks.reduce((sum, f) => sum + (f.satisfaction_rating || 0), 0) / feedbacks.filter(f => f.satisfaction_rating).length).toFixed(1)
    : 0;

  // SME growth over time (mock data - would come from actual timestamps)
  const growthData = [
    { month: 'Jan', smes: 12, campaigns: 25 },
    { month: 'Feb', smes: 18, campaigns: 35 },
    { month: 'Mar', smes: 25, campaigns: 48 },
    { month: 'Apr', smes: 32, campaigns: 62 },
    { month: 'May', smes: 41, campaigns: 78 },
    { month: 'Jun', smes: businesses.length, campaigns: campaigns.length },
  ];

  // Campaign performance by channel
  const channelPerformance = ['instagram', 'facebook', 'email', 'whatsapp', 'linkedin'].map(channel => {
    const channelCampaigns = campaigns.filter(c => c.channel === channel);
    return {
      channel: channel.charAt(0).toUpperCase() + channel.slice(1),
      campaigns: channelCampaigns.length,
      impressions: channelCampaigns.reduce((sum, c) => sum + (c.impressions || 0), 0),
      conversions: channelCampaigns.reduce((sum, c) => sum + (c.conversions || 0), 0),
    };
  }).filter(d => d.campaigns > 0);

  // Content performance
  const contentPerformance = contents
    .sort((a, b) => (b.usage_count || 0) - (a.usage_count || 0))
    .slice(0, 8)
    .map(c => ({
      name: c.title?.substring(0, 12) + '...' || 'Untitled',
      usage: c.usage_count || 0,
      rating: c.avg_rating || 0
    }));

  // Satisfaction distribution
  const satisfactionData = [1, 2, 3, 4, 5].map(rating => ({
    rating: `${rating} Star`,
    count: feedbacks.filter(f => f.satisfaction_rating === rating).length
  }));

  // Industry performance
  const industryPerformance = Object.entries(
    businesses.reduce((acc, b) => {
      const industry = b.industry || 'other';
      if (!acc[industry]) acc[industry] = { count: 0, campaigns: 0 };
      acc[industry].count++;
      acc[industry].campaigns += campaigns.filter(c => c.business_id === b.id).length;
      return acc;
    }, {})
  ).map(([industry, data]) => ({
    industry: industry.replace(/_/g, ' '),
    smes: data.count,
    campaigns: data.campaigns
  }));

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-white px-4 py-3 rounded-xl shadow-xl border border-slate-100">
          <p className="font-medium text-slate-900 mb-2">{label}</p>
          {payload.map((entry, index) => (
            <p key={index} className="text-sm" style={{ color: entry.color }}>
              {entry.name}: <span className="font-semibold">{entry.value.toLocaleString()}</span>
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  if (businessLoading) {
    return (
      <div className="space-y-6">
        <Skeleton className="h-10 w-64" />
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          {[...Array(4)].map((_, i) => <Skeleton key={i} className="h-32" />)}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
        <div>
          <h1 className="text-2xl lg:text-3xl font-bold text-slate-900 flex items-center gap-3">
            <BarChart3 className="h-8 w-8 text-blue-600" />
            System Analytics
          </h1>
          <p className="text-slate-500 mt-1">
            Comprehensive analytics across all SMEs and campaigns
          </p>
        </div>
        <Button variant="outline">
          <Download className="h-4 w-4 mr-2" />
          Export Report
        </Button>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          title="Total SMEs"
          value={businesses.length}
          icon={Building2}
          color="blue"
          trend="up"
          trendValue="+23%"
        />
        <StatCard
          title="Total Campaigns"
          value={campaigns.length}
          icon={Target}
          color="violet"
          trend="up"
          trendValue="+18%"
        />
        <StatCard
          title="Rec Usage Rate"
          value={`${recUsageRate}%`}
          icon={TrendingUp}
          color="emerald"
        />
        <StatCard
          title="Avg Satisfaction"
          value={`${avgSatisfaction}/5`}
          icon={Star}
          color="amber"
        />
      </div>

      {/* Growth Chart */}
      <Card className="border-0 shadow-sm">
        <CardHeader>
          <CardTitle className="text-lg">Platform Growth</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={growthData} margin={{ top: 20, right: 20, left: 0, bottom: 20 }}>
                <defs>
                  <linearGradient id="colorSmes" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                  </linearGradient>
                  <linearGradient id="colorCampaigns" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" vertical={false} />
                <XAxis dataKey="month" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip content={<CustomTooltip />} />
                <Legend />
                <Area type="monotone" dataKey="smes" stroke="#3b82f6" strokeWidth={2} fill="url(#colorSmes)" name="SMEs" />
                <Area type="monotone" dataKey="campaigns" stroke="#8b5cf6" strokeWidth={2} fill="url(#colorCampaigns)" name="Campaigns" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Charts Row */}
      <div className="grid lg:grid-cols-2 gap-6">
        {/* Channel Performance */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <CardTitle className="text-lg">Channel Performance</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={channelPerformance} margin={{ top: 20, right: 20, left: 0, bottom: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" vertical={false} />
                  <XAxis dataKey="channel" axisLine={false} tickLine={false} />
                  <YAxis axisLine={false} tickLine={false} />
                  <Tooltip content={<CustomTooltip />} />
                  <Legend />
                  <Bar dataKey="campaigns" fill="#3b82f6" name="Campaigns" radius={[8, 8, 0, 0]} />
                  <Bar dataKey="conversions" fill="#10b981" name="Conversions" radius={[8, 8, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>

        {/* Satisfaction Distribution */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <CardTitle className="text-lg">Satisfaction Distribution</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={satisfactionData} margin={{ top: 20, right: 20, left: 0, bottom: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" vertical={false} />
                  <XAxis dataKey="rating" axisLine={false} tickLine={false} />
                  <YAxis axisLine={false} tickLine={false} />
                  <Tooltip content={<CustomTooltip />} />
                  <Bar dataKey="count" fill="#f59e0b" name="Responses" radius={[8, 8, 0, 0]}>
                    {satisfactionData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Industry & Content Performance */}
      <div className="grid lg:grid-cols-2 gap-6">
        {/* Industry Performance */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <CardTitle className="text-lg">Performance by Industry</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={industryPerformance} layout="vertical" margin={{ left: 80 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" horizontal={false} />
                  <XAxis type="number" axisLine={false} tickLine={false} />
                  <YAxis type="category" dataKey="industry" axisLine={false} tickLine={false} className="capitalize" />
                  <Tooltip content={<CustomTooltip />} />
                  <Legend />
                  <Bar dataKey="smes" fill="#3b82f6" name="SMEs" radius={[0, 8, 8, 0]} />
                  <Bar dataKey="campaigns" fill="#8b5cf6" name="Campaigns" radius={[0, 8, 8, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>

        {/* Content Usage */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <CardTitle className="text-lg">Top Content Templates</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={contentPerformance} layout="vertical" margin={{ left: 80 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" horizontal={false} />
                  <XAxis type="number" axisLine={false} tickLine={false} />
                  <YAxis type="category" dataKey="name" axisLine={false} tickLine={false} />
                  <Tooltip content={<CustomTooltip />} />
                  <Bar dataKey="usage" fill="#10b981" name="Usage Count" radius={[0, 8, 8, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Summary Stats */}
      <Card className="border-0 shadow-sm">
        <CardHeader>
          <CardTitle className="text-lg">System Summary</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
            <div className="text-center p-6 rounded-xl bg-blue-50">
              <p className="text-3xl font-bold text-blue-700">{totalImpressions.toLocaleString()}</p>
              <p className="text-sm text-blue-600 mt-1">Total Impressions</p>
            </div>
            <div className="text-center p-6 rounded-xl bg-emerald-50">
              <p className="text-3xl font-bold text-emerald-700">{totalConversions.toLocaleString()}</p>
              <p className="text-sm text-emerald-600 mt-1">Total Conversions</p>
            </div>
            <div className="text-center p-6 rounded-xl bg-violet-50">
              <p className="text-3xl font-bold text-violet-700">${totalRevenue.toLocaleString()}</p>
              <p className="text-sm text-violet-600 mt-1">Total Revenue</p>
            </div>
            <div className="text-center p-6 rounded-xl bg-amber-50">
              <p className="text-3xl font-bold text-amber-700">{interactions.length.toLocaleString()}</p>
              <p className="text-sm text-amber-600 mt-1">Customer Interactions</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}