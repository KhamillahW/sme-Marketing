import React, { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent, CardDescription } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Switch } from "@/components/ui/switch";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { toast } from "sonner";
import { 
  Settings, 
  Bell,
  Shield,
  Database,
  Mail,
  Save,
  RefreshCw,
  Globe
} from "lucide-react";

export default function AdminSettings() {
  const [settings, setSettings] = useState({
    emailNotifications: true,
    autoRecommendations: true,
    dataRetention: 365,
    maxRecommendations: 10,
    systemName: "SME Marketing Platform",
    supportEmail: "support@example.com",
    enableFeedback: true,
    enableAnalytics: true
  });

  const handleSave = () => {
    toast.success("Settings saved successfully!");
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl lg:text-3xl font-bold text-slate-900 flex items-center gap-3">
          <Settings className="h-8 w-8 text-slate-600" />
          System Settings
        </h1>
        <p className="text-slate-500 mt-1">
          Configure system-wide settings and preferences
        </p>
      </div>

      <Tabs defaultValue="general" className="space-y-6">
        <TabsList className="bg-slate-100">
          <TabsTrigger value="general" className="data-[state=active]:bg-white">
            <Globe className="h-4 w-4 mr-2" />
            General
          </TabsTrigger>
          <TabsTrigger value="notifications" className="data-[state=active]:bg-white">
            <Bell className="h-4 w-4 mr-2" />
            Notifications
          </TabsTrigger>
          <TabsTrigger value="recommendations" className="data-[state=active]:bg-white">
            <RefreshCw className="h-4 w-4 mr-2" />
            Recommendations
          </TabsTrigger>
          <TabsTrigger value="data" className="data-[state=active]:bg-white">
            <Database className="h-4 w-4 mr-2" />
            Data
          </TabsTrigger>
        </TabsList>

        {/* General Settings */}
        <TabsContent value="general">
          <Card className="border-0 shadow-sm">
            <CardHeader>
              <CardTitle className="text-lg">General Settings</CardTitle>
              <CardDescription>Basic system configuration</CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="space-y-2">
                <Label htmlFor="systemName">System Name</Label>
                <Input
                  id="systemName"
                  value={settings.systemName}
                  onChange={(e) => setSettings(prev => ({ ...prev, systemName: e.target.value }))}
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="supportEmail">Support Email</Label>
                <Input
                  id="supportEmail"
                  type="email"
                  value={settings.supportEmail}
                  onChange={(e) => setSettings(prev => ({ ...prev, supportEmail: e.target.value }))}
                />
              </div>

              <div className="flex items-center justify-between p-4 rounded-xl bg-slate-50">
                <div>
                  <p className="font-medium text-slate-900">Enable Feedback Collection</p>
                  <p className="text-sm text-slate-500">Allow SMEs to submit feedback</p>
                </div>
                <Switch
                  checked={settings.enableFeedback}
                  onCheckedChange={(checked) => setSettings(prev => ({ ...prev, enableFeedback: checked }))}
                />
              </div>

              <div className="flex items-center justify-between p-4 rounded-xl bg-slate-50">
                <div>
                  <p className="font-medium text-slate-900">Enable Analytics Tracking</p>
                  <p className="text-sm text-slate-500">Track platform usage and performance</p>
                </div>
                <Switch
                  checked={settings.enableAnalytics}
                  onCheckedChange={(checked) => setSettings(prev => ({ ...prev, enableAnalytics: checked }))}
                />
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Notifications */}
        <TabsContent value="notifications">
          <Card className="border-0 shadow-sm">
            <CardHeader>
              <CardTitle className="text-lg">Notification Settings</CardTitle>
              <CardDescription>Configure email and system notifications</CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="flex items-center justify-between p-4 rounded-xl bg-slate-50">
                <div>
                  <p className="font-medium text-slate-900">Email Notifications</p>
                  <p className="text-sm text-slate-500">Send email alerts to SMEs</p>
                </div>
                <Switch
                  checked={settings.emailNotifications}
                  onCheckedChange={(checked) => setSettings(prev => ({ ...prev, emailNotifications: checked }))}
                />
              </div>

              <div className="p-4 rounded-xl border border-slate-200">
                <h4 className="font-medium text-slate-900 mb-4">Email Triggers</h4>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">New recommendation available</span>
                    <Switch defaultChecked />
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Campaign performance alerts</span>
                    <Switch defaultChecked />
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Weekly analytics summary</span>
                    <Switch />
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Task reminders</span>
                    <Switch defaultChecked />
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Recommendations */}
        <TabsContent value="recommendations">
          <Card className="border-0 shadow-sm">
            <CardHeader>
              <CardTitle className="text-lg">Recommendation Engine</CardTitle>
              <CardDescription>Configure content recommendation behavior</CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="flex items-center justify-between p-4 rounded-xl bg-slate-50">
                <div>
                  <p className="font-medium text-slate-900">Auto-generate Recommendations</p>
                  <p className="text-sm text-slate-500">Automatically create recommendations for new SMEs</p>
                </div>
                <Switch
                  checked={settings.autoRecommendations}
                  onCheckedChange={(checked) => setSettings(prev => ({ ...prev, autoRecommendations: checked }))}
                />
              </div>

              <div className="space-y-2">
                <Label htmlFor="maxRec">Maximum Recommendations per SME</Label>
                <Input
                  id="maxRec"
                  type="number"
                  value={settings.maxRecommendations}
                  onChange={(e) => setSettings(prev => ({ ...prev, maxRecommendations: parseInt(e.target.value) }))}
                  className="max-w-xs"
                />
                <p className="text-sm text-slate-500">Limit the number of pending recommendations</p>
              </div>

              <div className="p-4 rounded-xl border border-slate-200">
                <h4 className="font-medium text-slate-900 mb-4">Recommendation Factors</h4>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Industry matching</span>
                    <span className="text-sm font-medium text-slate-900">40%</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Marketing goal alignment</span>
                    <span className="text-sm font-medium text-slate-900">30%</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Past engagement</span>
                    <span className="text-sm font-medium text-slate-900">20%</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Similar SME performance</span>
                    <span className="text-sm font-medium text-slate-900">10%</span>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Data Settings */}
        <TabsContent value="data">
          <Card className="border-0 shadow-sm">
            <CardHeader>
              <CardTitle className="text-lg">Data Management</CardTitle>
              <CardDescription>Configure data retention and storage</CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="space-y-2">
                <Label htmlFor="retention">Data Retention Period (days)</Label>
                <Input
                  id="retention"
                  type="number"
                  value={settings.dataRetention}
                  onChange={(e) => setSettings(prev => ({ ...prev, dataRetention: parseInt(e.target.value) }))}
                  className="max-w-xs"
                />
                <p className="text-sm text-slate-500">How long to keep historical data</p>
              </div>

              <div className="p-4 rounded-xl border border-amber-200 bg-amber-50">
                <div className="flex items-start gap-3">
                  <Shield className="h-5 w-5 text-amber-600 mt-0.5" />
                  <div>
                    <p className="font-medium text-amber-900">Data Security</p>
                    <p className="text-sm text-amber-700 mt-1">
                      All SME data is encrypted at rest and in transit. Each SME can only access their own data.
                    </p>
                  </div>
                </div>
              </div>

              <div className="p-4 rounded-xl border border-slate-200">
                <h4 className="font-medium text-slate-900 mb-4">Storage Statistics</h4>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Total records</span>
                    <span className="text-sm font-medium text-slate-900">12,847</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Storage used</span>
                    <span className="text-sm font-medium text-slate-900">2.3 GB</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-slate-600">Last backup</span>
                    <span className="text-sm font-medium text-slate-900">Today, 3:00 AM</span>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>

      {/* Save Button */}
      <div className="flex justify-end">
        <Button
          onClick={handleSave}
          className="bg-gradient-to-r from-blue-600 to-violet-600 hover:from-blue-700 hover:to-violet-700"
        >
          <Save className="h-4 w-4 mr-2" />
          Save Settings
        </Button>
      </div>
    </div>
  );
}