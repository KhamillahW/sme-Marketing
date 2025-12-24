import React, { useState, useEffect } from "react";
import { base44 } from "@/api/base44Client";
import { useQuery } from "@tanstack/react-query";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Badge } from "@/components/ui/badge";
import { toast } from "sonner";
import ReactMarkdown from "react-markdown";
import { 
  Sparkles, 
  Copy,
  Download,
  Loader2,
  Wand2
} from "lucide-react";

export default function AIContentGenerator() {
  const [user, setUser] = useState(null);
  const [business, setBusiness] = useState(null);
  const [generating, setGenerating] = useState(false);
  const [generatedContent, setGeneratedContent] = useState(null);
  const [formData, setFormData] = useState({
    content_type: "social_post",
    platform: "instagram",
    topic: "",
    tone: "professional",
    length: "medium",
    additional_context: ""
  });

  useEffect(() => {
    const loadUser = async () => {
      try {
        const currentUser = await base44.auth.me();
        setUser(currentUser);
      } catch (e) {
        console.log("User not logged in");
      }
    };
    loadUser();
  }, []);

  const { data: businesses = [] } = useQuery({
    queryKey: ['sme-business'],
    queryFn: () => base44.entities.SMEBusiness.list(),
  });

  useEffect(() => {
    if (businesses.length > 0 && user) {
      const userBusiness = businesses.find(b => b.owner_email === user.email) || businesses[0];
      setBusiness(userBusiness);
    }
  }, [businesses, user]);

  const generateContent = async () => {
    if (!formData.topic) {
      toast.error("Please enter a topic");
      return;
    }

    setGenerating(true);
    try {
      const prompt = `You are a professional marketing content writer for ${business?.business_name || 'a business'} in the ${business?.industry || 'general'} industry.

Business Context:
- Industry: ${business?.industry || 'General'}
- Target Audience: ${business?.target_audience || 'General audience'}
- Marketing Goals: ${business?.marketing_goals?.join(', ') || 'Engagement'}

Content Requirements:
- Type: ${formData.content_type}
- Platform: ${formData.platform}
- Topic: ${formData.topic}
- Tone: ${formData.tone}
- Length: ${formData.length}
${formData.additional_context ? `- Additional Context: ${formData.additional_context}` : ''}

Generate engaging, platform-optimized content that:
1. Matches the specified tone and length
2. Includes relevant emojis and hashtags (for social media)
3. Has a clear call-to-action
4. Is ready to post/publish

Provide the content in a clean, ready-to-use format.`;

      const response = await base44.integrations.Core.InvokeLLM({
        prompt: prompt,
        response_json_schema: {
          type: "object",
          properties: {
            content: { type: "string" },
            suggested_hashtags: { type: "array", items: { type: "string" } },
            posting_tips: { type: "string" },
            best_posting_time: { type: "string" }
          }
        }
      });

      setGeneratedContent(response);
      toast.success("Content generated successfully!");
    } catch (error) {
      toast.error("Failed to generate content");
      console.error(error);
    } finally {
      setGenerating(false);
    }
  };

  const copyToClipboard = () => {
    if (generatedContent?.content) {
      navigator.clipboard.writeText(generatedContent.content);
      toast.success("Content copied to clipboard!");
    }
  };

  const contentTypes = [
    { value: "social_post", label: "Social Media Post" },
    { value: "blog_idea", label: "Blog Post" },
    { value: "email_template", label: "Email Campaign" },
    { value: "ad_copy", label: "Ad Copy" },
    { value: "video_script", label: "Video Script" },
  ];

  const platforms = [
    "instagram", "facebook", "linkedin", "tiktok", "twitter", "email"
  ];

  const tones = [
    { value: "professional", label: "Professional" },
    { value: "casual", label: "Casual & Friendly" },
    { value: "witty", label: "Witty & Humorous" },
    { value: "inspiring", label: "Inspiring" },
    { value: "educational", label: "Educational" },
  ];

  const lengths = [
    { value: "short", label: "Short (< 100 words)" },
    { value: "medium", label: "Medium (100-300 words)" },
    { value: "long", label: "Long (300+ words)" },
  ];

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl lg:text-3xl font-bold text-slate-900 flex items-center gap-3">
          <Sparkles className="h-8 w-8 text-violet-600" />
          AI Content Generator
        </h1>
        <p className="text-slate-500 mt-1">
          Generate professional marketing content in seconds using AI
        </p>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        {/* Input Form */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <CardTitle className="text-lg flex items-center gap-2">
              <Wand2 className="h-5 w-5 text-violet-600" />
              Content Settings
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <Label>Content Type</Label>
              <Select
                value={formData.content_type}
                onValueChange={(value) => setFormData(prev => ({ ...prev, content_type: value }))}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  {contentTypes.map((type) => (
                    <SelectItem key={type.value} value={type.value}>{type.label}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label>Platform</Label>
              <Select
                value={formData.platform}
                onValueChange={(value) => setFormData(prev => ({ ...prev, platform: value }))}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  {platforms.map((platform) => (
                    <SelectItem key={platform} value={platform} className="capitalize">
                      {platform}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label htmlFor="topic">Topic / Main Message *</Label>
              <Input
                id="topic"
                value={formData.topic}
                onChange={(e) => setFormData(prev => ({ ...prev, topic: e.target.value }))}
                placeholder="e.g., New product launch, Holiday sale, Customer success story"
              />
            </div>

            <div className="space-y-2">
              <Label>Tone</Label>
              <Select
                value={formData.tone}
                onValueChange={(value) => setFormData(prev => ({ ...prev, tone: value }))}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  {tones.map((tone) => (
                    <SelectItem key={tone.value} value={tone.value}>{tone.label}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label>Length</Label>
              <Select
                value={formData.length}
                onValueChange={(value) => setFormData(prev => ({ ...prev, length: value }))}
              >
                <SelectTrigger>
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  {lengths.map((length) => (
                    <SelectItem key={length.value} value={length.value}>{length.label}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label htmlFor="context">Additional Context (Optional)</Label>
              <Textarea
                id="context"
                value={formData.additional_context}
                onChange={(e) => setFormData(prev => ({ ...prev, additional_context: e.target.value }))}
                placeholder="Any specific details, keywords, or requirements..."
                rows={3}
              />
            </div>

            <Button
              onClick={generateContent}
              disabled={generating}
              className="w-full bg-gradient-to-r from-violet-600 to-purple-600 hover:from-violet-700 hover:to-purple-700"
            >
              {generating ? (
                <>
                  <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                  Generating...
                </>
              ) : (
                <>
                  <Sparkles className="h-4 w-4 mr-2" />
                  Generate Content
                </>
              )}
            </Button>
          </CardContent>
        </Card>

        {/* Output */}
        <Card className="border-0 shadow-sm">
          <CardHeader>
            <div className="flex items-center justify-between">
              <CardTitle className="text-lg">Generated Content</CardTitle>
              {generatedContent && (
                <Button variant="outline" size="sm" onClick={copyToClipboard}>
                  <Copy className="h-4 w-4 mr-2" />
                  Copy
                </Button>
              )}
            </div>
          </CardHeader>
          <CardContent>
            {generating ? (
              <div className="flex flex-col items-center justify-center py-12">
                <Loader2 className="h-12 w-12 text-violet-600 animate-spin mb-4" />
                <p className="text-slate-600">Creating your content...</p>
              </div>
            ) : generatedContent ? (
              <div className="space-y-4">
                <div className="p-4 rounded-xl bg-slate-50 border border-slate-200">
                  <ReactMarkdown className="prose prose-sm max-w-none">
                    {generatedContent.content}
                  </ReactMarkdown>
                </div>

                {generatedContent.suggested_hashtags?.length > 0 && (
                  <div>
                    <p className="text-sm font-medium text-slate-700 mb-2">Suggested Hashtags:</p>
                    <div className="flex flex-wrap gap-2">
                      {generatedContent.suggested_hashtags.map((tag, i) => (
                        <Badge key={i} variant="secondary">#{tag}</Badge>
                      ))}
                    </div>
                  </div>
                )}

                {generatedContent.posting_tips && (
                  <div className="p-3 rounded-lg bg-blue-50 border border-blue-200">
                    <p className="text-sm font-medium text-blue-900 mb-1"> Posting Tips</p>
                    <p className="text-sm text-blue-700">{generatedContent.posting_tips}</p>
                  </div>
                )}

                {generatedContent.best_posting_time && (
                  <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200">
                    <p className="text-sm font-medium text-emerald-900 mb-1"> Best Time to Post</p>
                    <p className="text-sm text-emerald-700">{generatedContent.best_posting_time}</p>
                  </div>
                )}
              </div>
            ) : (
              <div className="flex flex-col items-center justify-center py-12 text-center">
                <Sparkles className="h-12 w-12 text-slate-300 mb-4" />
                <p className="text-slate-600">Your generated content will appear here</p>
                <p className="text-sm text-slate-500 mt-1">Fill in the settings and click Generate</p>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}