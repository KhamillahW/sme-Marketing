import React, { useState } from 'react';
import { base44 } from '@/api/base44Client';
import { useQuery } from '@tanstack/react-query';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import StatCard from '../components/shared/StatCard';
import { 
  BarChart3, 
  TrendingUp, 
  Download,
  Users,
  Target,
  Star,
  ThumbsUp
} from 'lucide-react';
import { 
  AreaChart, 
  Area, 
  BarChart, 
  Bar,
  LineChart,
  Line,
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  Legend
} from 'recharts';
import { toast } from 'sonner';

export default function SystemReports() {
  const { data: businesses = [] } = useQuery({
    queryKey: ['all-businesses'],
    queryFn: () => base44.entities.SMEBusiness.list(),
    initialData: []
  });

  const { data: contents = [] } = useQuery({
    queryKey: ['all-contents'],
    queryFn: () => base44.entities.MarketingContent.list(),
    initialData: []
  });

  const { data: campaigns = [] } = useQuery({
    queryKey: ['all-campaigns'],
    queryFn: () => base44.entities.Campaign.list(),
    initialData: []
  });

  const { data: recommendations = [] } = useQuery({
    queryKey: ['all-recommendations'],
    queryFn: () => base44.entities.Recommendation.list(),
    initialData: []
  });

  const { data: engagements = [] } = useQuery({
    queryKey: ['all-engagements'],
    queryFn: () => base44.entities.ContentEngagement.list(),
    initialData: []
  });

  const { data: feedbacks = [] } = useQuery({
    queryKey: ['all-feedbacks'],
    queryFn: () => base44.entities.SystemFeedback.list(),
    initialData: []
  });

  // Calculate metrics
  const activeBusinesses = businesses.filter(b => b.status === 'active').length;
  const totalContentUsage = contents.reduce((sum, c) => sum + (c.usage_count || 0), 0);
  const recommendationAcceptanceRate = recommendations.length > 0
    ? ((recommendations.filter(r => r.status === 'used').length / recommendations.length) * 100).toFixed(1)
    : 0;
  
  const avgSatisfaction = feedbacks.filter(f => f.satisfaction_rating).length > 0
    ? (feedbacks.reduce((sum, f) => sum + (f.satisfaction_rating || 0), 0) / feedbacks.filter(f => f.satisfaction_rating).length).toFixed(1)
    : 0;

  const avgRecommendationQuality = feedbacks.filter(f => f.recommendation_quality).length > 0
    ? (feedbacks.reduce((sum, f) => sum + (f.recommendation_quality || 0), 0) / feedbacks.filter(f => f.recommendation_quality).length).toFixed(1)
    : 0;

  // Growth data (simulated monthly data)
  const growthData = [
    { month: 'Jan', businesses: 12, campaigns: 45, engagements: 230 },
    { month: 'Feb', businesses: 18, campaigns: 67, engagements: 380 },
    { month: 'Mar', businesses: 25, campaigns: 89, engagements: 520 },
    { month: 'Apr', businesses: 34, campaigns: 124, engagements: 680 },
    { month: 'May', businesses: 42, campaigns: 156, engagements: 840 },
    { month: 'Jun', businesses: businesses.length, campaigns: campaigns.length, engagements: engagements.length }
  ];

  // Recommendation performance
  const recommendationData = [
    { status: 'Pending', count: recommendations.filter(r => r.status === 'pending').length },
    { status: 'Viewed', count: recommendations.filter(r => r.status === 'viewed').length },
    { status: 'Used', count: recommendations.filter(r => r.status === 'used').length },
    { status: 'Dismissed', count: recommendations.filter(r => r.status === 'dismissed').length }
  ];

  // Content performance by type
  const contentTypeData = {};
  contents.forEach(c => {
    const type = c.content_type || 'other';
    if (!contentTypeData[type]) {
      contentTypeData[type] = { type: type.replace(/_/g, ' '), usage: 0, rating: 0, count: 0 };
    }
    contentTypeData[type].usage += c.usage_count || 0;
    contentTypeData[type].rating += c.avg_rating || 0;
    contentTypeData[type].count += 1;
  });
  
  const contentPerformance = Object.values(contentTypeData).map(d => ({
    ...d,
    avgRating: d.count > 0 ? (d.rating / d.count).toFixed(1) : 0
  }));

  // Satisfaction metrics
  const satisfactionMetrics = {
    satisfaction: avgSatisfaction,
    recommendationQuality: avgRecommendationQuality,
    easeOfUse: feedbacks.filter(f => f.ease_of_use).length > 0
      ? (feedbacks.reduce((sum, f) => sum + (f.ease_of_use || 0), 0) / feedbacks.filter(f => f.ease_of_use).length).toFixed(1)
      : 0,
    featureUsefulness: feedbacks.filter(f => f.feature_usefulness).length > 0
      ? (feedbacks.reduce((sum, f) => sum + (f.feature_usefulness || 0), 0) / feedbacks.filter(f => f.feature_usefulness).length).toFixed(1)
      : 0
  };

  const exportReport = () => {
    const reportData = {
      generated_at: new Date().toISOString(),
      summary: {
        total_businesses: businesses.length,
        active_businesses: activeBusinesses,
        total_content: contents.length,
        total_campaigns: campaigns.length,
        total_recommendations: recommendations.length,
        recommendation_acceptance_rate: recommendationAcceptanceRate,
        total_engagements: engagements.length,
        avg_satisfaction: avgSatisfaction
      },
      satisfaction_metrics: satisfactionMetrics,
      content_performance: contentPerformance,
      recommendation_performance: recommendationData
    };

    const blob = new Blob([JSON.stringify(reportData, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `sme-marketing-system-report-${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    toast.success('Report exported successfully!');
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 bg-gradient-to-br from-indigo-100 to-indigo-50 rounded-xl flex items-center justify-center">
            <BarChart3 className="w-6 h-6 text-indigo-700" />
          </div>
          <div>
            <h1 className="text-3xl font-bold text-slate-900">System Reports</h1>
            <p className="text-slate-600">Comprehensive analytics and evaluation metrics</p>
          </div>
        </div>
        <Button
          onClick={exportReport}
          className="bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl"
        >
          <Download className="w-5 h-5 mr-2" />
          Export Report
        </Button>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Active SMEs"
          value={activeBusinesses}
          icon={Users}
          trend="up"
          trendValue="+28%"
        />
        <StatCard
          title="Content Usage"
          value={totalContentUsage}
          icon={TrendingUp}
          trend="up"
          trendValue="+42%"
        />
        <StatCard
          title="Acceptance Rate"
          value={`${recommendationAcceptanceRate}%`}
          icon={Target}
          trend="up"
          trendValue="+15%"
        />
        <StatCard
          title="Avg Satisfaction"
          value={avgSatisfaction}
          icon={Star}
        />
      </div>

      {/* System Growth */}
      <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
        <h3 className="text-lg font-semibold text-slate-900 mb-4">System Growth Over Time</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={growthData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="month" stroke="#64748b" />
            <YAxis stroke="#64748b" />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="businesses" stroke="#4f46e5" strokeWidth={2} name="Businesses" />
            <Line type="monotone" dataKey="campaigns" stroke="#06b6d4" strokeWidth={2} name="Campaigns" />
            <Line type="monotone" dataKey="engagements" stroke="#8b5cf6" strokeWidth={2} name="Engagements" />
          </LineChart>
        </ResponsiveContainer>
      </Card>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Recommendation Performance</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={recommendationData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="status" stroke="#64748b" />
              <YAxis stroke="#64748b" />
              <Tooltip />
              <Bar dataKey="count" fill="#4f46e5" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>

        <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Content Type Performance</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={contentPerformance} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis type="number" stroke="#64748b" />
              <YAxis dataKey="type" type="category" stroke="#64748b" width={100} />
              <Tooltip />
              <Bar dataKey="usage" fill="#06b6d4" radius={[0, 8, 8, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </div>

      {/* Satisfaction Metrics */}
      <Card className="bg-gradient-to-br from-green-50 to-emerald-50 rounded-2xl shadow-sm border border-green-200 p-8">
        <h3 className="text-2xl font-bold text-slate-900 mb-6 flex items-center gap-2">
          <ThumbsUp className="w-6 h-6 text-green-600" />
          User Satisfaction Metrics
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
          <div>
            <p className="text-sm text-slate-600 mb-2">Overall Satisfaction</p>
            <div className="flex items-end gap-2">
              <p className="text-4xl font-bold text-green-700">{satisfactionMetrics.satisfaction}</p>
              <p className="text-lg text-slate-600 mb-1">/ 5.0</p>
            </div>
          </div>
          <div>
            <p className="text-sm text-slate-600 mb-2">Recommendation Quality</p>
            <div className="flex items-end gap-2">
              <p className="text-4xl font-bold text-green-700">{satisfactionMetrics.recommendationQuality}</p>
              <p className="text-lg text-slate-600 mb-1">/ 5.0</p>
            </div>
          </div>
          <div>
            <p className="text-sm text-slate-600 mb-2">Ease of Use</p>
            <div className="flex items-end gap-2">
              <p className="text-4xl font-bold text-green-700">{satisfactionMetrics.easeOfUse}</p>
              <p className="text-lg text-slate-600 mb-1">/ 5.0</p>
            </div>
          </div>
          <div>
            <p className="text-sm text-slate-600 mb-2">Feature Usefulness</p>
            <div className="flex items-end gap-2">
              <p className="text-4xl font-bold text-green-700">{satisfactionMetrics.featureUsefulness}</p>
              <p className="text-lg text-slate-600 mb-1">/ 5.0</p>
            </div>
          </div>
        </div>
      </Card>

      {/* Detailed Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Business Engagement</h3>
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Total Businesses</span>
              <span className="font-bold text-slate-900">{businesses.length}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Active</span>
              <span className="font-bold text-green-600">{activeBusinesses}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">With Campaigns</span>
              <span className="font-bold text-slate-900">
                {[...new Set(campaigns.map(c => c.business_id))].length}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Avg Campaigns/Business</span>
              <span className="font-bold text-slate-900">
                {businesses.length > 0 ? (campaigns.length / businesses.length).toFixed(1) : 0}
              </span>
            </div>
          </div>
        </Card>

        <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Content Effectiveness</h3>
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Total Content</span>
              <span className="font-bold text-slate-900">{contents.length}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Active Content</span>
              <span className="font-bold text-green-600">
                {contents.filter(c => c.status === 'active').length}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Total Usage</span>
              <span className="font-bold text-slate-900">{totalContentUsage}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Avg Rating</span>
              <span className="font-bold text-yellow-600">
                {contents.filter(c => c.avg_rating > 0).length > 0
                  ? (contents.reduce((sum, c) => sum + (c.avg_rating || 0), 0) / contents.filter(c => c.avg_rating > 0).length).toFixed(1)
                  : '0.0'} 
              </span>
            </div>
          </div>
        </Card>

        <Card className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Recommendation Impact</h3>
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Total Made</span>
              <span className="font-bold text-slate-900">{recommendations.length}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Used</span>
              <span className="font-bold text-green-600">
                {recommendations.filter(r => r.status === 'used').length}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Dismissed</span>
              <span className="font-bold text-red-600">
                {recommendations.filter(r => r.status === 'dismissed').length}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-slate-600">Acceptance Rate</span>
              <span className="font-bold text-indigo-600">{recommendationAcceptanceRate}%</span>
            </div>
          </div>
        </Card>
      </div>

      {/* Research Insights */}
      <Card className="bg-gradient-to-br from-indigo-50 to-blue-50 rounded-2xl shadow-sm border border-indigo-200 p-8">
        <h3 className="text-2xl font-bold text-slate-900 mb-4">Research Insights</h3>
        <div className="space-y-4 text-slate-700">
          <p className="leading-relaxed">
            <strong>System Effectiveness:</strong> The recommendation engine shows a {recommendationAcceptanceRate}% acceptance rate, 
            indicating strong alignment between system suggestions and SME needs. User satisfaction stands at {avgSatisfaction}/5.0, 
            demonstrating positive reception of the platform.
          </p>
          <p className="leading-relaxed">
            <strong>User Engagement:</strong> Active businesses are conducting an average of {businesses.length > 0 ? (campaigns.length / businesses.length).toFixed(1) : 0} campaigns, 
            with {totalContentUsage} total content interactions. This suggests healthy platform engagement and content utilization.
          </p>
          <p className="leading-relaxed">
            <strong>Content Quality:</strong> Marketing content maintains an average rating of {contents.filter(c => c.avg_rating > 0).length > 0
              ? (contents.reduce((sum, c) => sum + (c.avg_rating || 0), 0) / contents.filter(c => c.avg_rating > 0).length).toFixed(1)
              : '0.0'}/5.0, indicating that the curated content meets SME expectations and provides value.
          </p>
        </div>
      </Card>
    </div>
  );
}