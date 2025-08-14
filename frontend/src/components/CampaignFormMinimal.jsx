import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Checkbox } from "@/components/ui/checkbox";
import { toast } from "sonner";
import { motion } from "framer-motion";

const CAMPAIGN_OBJECTIVES = [
  "BRAND_AWARENESS", "CONVERSIONS", "LEAD_GENERATION",
  "TRAFFIC", "VIDEO_VIEWS", "POST_ENGAGEMENT",
  "REACH", "PAGE_LIKES", "APP_INSTALLS"
];

const GENDERS = ["male", "female"];
const PLATFORMS = ["facebook", "instagram", "twitter", "linkedin", "tiktok"];

export default function CampaignFormMinimal() {
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    brand_name: "",
    campaign_objective: "",
    industry_product_category: "",
    location_geo_details: "",
    total_budget: "",
    campaign_duration_days: "",
    min_age: "",
    max_age: "",
    target_audience_gender: [],
    platforms: [],
    brand_tone_voice: ""
  });

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleMultiSelect = (field, value) => {
    setFormData((prev) => {
      const exists = prev[field].includes(value);
      return {
        ...prev,
        [field]: exists ? prev[field].filter((v) => v !== value) : [...prev[field], value]
      };
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    // Validate form data
    if (!formData.brand_name || !formData.campaign_objective) {
      toast.error("Please fill in all required fields");
      setLoading(false);
      return;
    }

    if (formData.min_age && formData.max_age && parseInt(formData.min_age) >= parseInt(formData.max_age)) {
      toast.error("Max age must be greater than min age");
      setLoading(false);
      return;
    }

    try {
      // Prepare data for API (convert strings to numbers where needed)
      const submitData = {
        ...formData,
        total_budget: parseFloat(formData.total_budget),
        campaign_duration_days: parseInt(formData.campaign_duration_days),
        min_age: parseInt(formData.min_age),
        max_age: parseInt(formData.max_age)
      };

      console.log("🚀 Submitting data:", submitData);
      console.log("📡 Sending to URL: http://localhost:8001/campaigns");

      const response = await fetch("http://localhost:8001/campaigns", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-Tenant-ID": "default_tenant"
        },
        body: JSON.stringify(submitData)
      });

      console.log("📊 Response received:", response);
      console.log("📊 Response status:", response.status);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({ detail: "Unknown error" }));
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }

      const result = await response.json();
      toast.success(`Campaign "${formData.brand_name}" created successfully!`);
      console.log("🎉 Campaign created:", result);

      // Reset form after successful submission
      setFormData({
        brand_name: "",
        campaign_objective: "",
        industry_product_category: "",
        location_geo_details: "",
        total_budget: "",
        campaign_duration_days: "",
        min_age: "",
        max_age: "",
        target_audience_gender: [],
        platforms: [],
        brand_tone_voice: ""
      });

    } catch (error) {
      console.error("❌ Error creating campaign:", error);
      toast.error(`Failed to create campaign: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.4 }}
      className="flex justify-center items-center min-h-screen bg-white"
    >
      <Card className="w-full max-w-2xl border border-black/10 rounded-xl shadow-sm bg-white">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-black tracking-tight">
            Campaign Details
          </CardTitle>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-5 text-black">
            {/* Brand Name */}
            <div>
              <Label>Brand Name</Label>
              <Input
                name="brand_name"
                value={formData.brand_name}
                onChange={handleChange}
                required
                className="border-black/20 focus:border-black focus:ring-0 rounded-md"
              />
            </div>

            {/* Campaign Objective */}
            <div>
              <Label>Campaign Objective</Label>
              <Select
                value={formData.campaign_objective}
                onValueChange={(v) => setFormData({ ...formData, campaign_objective: v })}
              >
                <SelectTrigger className="border-black/20 focus:border-black focus:ring-0 rounded-md">
                  <SelectValue placeholder="Select Objective" />
                </SelectTrigger>
                <SelectContent>
                  {CAMPAIGN_OBJECTIVES.map((obj) => (
                    <SelectItem key={obj} value={obj}>{obj.replace("_", " ")}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            {/* Industry */}
            <div>
              <Label>Industry / Product Category</Label>
              <Input
                name="industry_product_category"
                value={formData.industry_product_category}
                onChange={handleChange}
                className="border-black/20 focus:border-black focus:ring-0 rounded-md"
              />
            </div>

            {/* Location */}
            <div>
              <Label>Location / Geo Details</Label>
              <Input
                name="location_geo_details"
                value={formData.location_geo_details}
                onChange={handleChange}
                className="border-black/20 focus:border-black focus:ring-0 rounded-md"
              />
            </div>

            {/* Budget & Duration */}
            <div className="grid grid-cols-2 gap-4">
              <div>
                <Label>Total Budget ($)</Label>
                <Input
                  type="number"
                  name="total_budget"
                  value={formData.total_budget}
                  onChange={handleChange}
                  className="border-black/20 focus:border-black focus:ring-0 rounded-md"
                />
              </div>
              <div>
                <Label>Duration (days)</Label>
                <Input
                  type="number"
                  name="campaign_duration_days"
                  value={formData.campaign_duration_days}
                  onChange={handleChange}
                  className="border-black/20 focus:border-black focus:ring-0 rounded-md"
                />
              </div>
            </div>

            {/* Age Range */}
            <div className="grid grid-cols-2 gap-4">
              <div>
                <Label>Min Age</Label>
                <Input
                  type="number"
                  name="min_age"
                  value={formData.min_age}
                  onChange={handleChange}
                  className="border-black/20 focus:border-black focus:ring-0 rounded-md"
                />
              </div>
              <div>
                <Label>Max Age</Label>
                <Input
                  type="number"
                  name="max_age"
                  value={formData.max_age}
                  onChange={handleChange}
                  className="border-black/20 focus:border-black focus:ring-0 rounded-md"
                />
              </div>
            </div>

            {/* Gender Multi-Select */}
            <div>
              <Label>Target Audience Gender</Label>
              <div className="flex gap-4 mt-1">
                {GENDERS.map((g) => (
                  <div key={g} className="flex items-center space-x-2">
                    <Checkbox
                      checked={formData.target_audience_gender.includes(g)}
                      onCheckedChange={() => handleMultiSelect("target_audience_gender", g)}
                    />
                    <span className="text-sm">{g}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Platforms Multi-Select */}
            <div>
              <Label>Platforms</Label>
              <div className="flex flex-wrap gap-4 mt-1">
                {PLATFORMS.map((p) => (
                  <div key={p} className="flex items-center space-x-2">
                    <Checkbox
                      checked={formData.platforms.includes(p)}
                      onCheckedChange={() => handleMultiSelect("platforms", p)}
                    />
                    <span className="text-sm">{p}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Brand Tone */}
            <div>
              <Label>Brand Tone & Voice</Label>
              <Input
                name="brand_tone_voice"
                value={formData.brand_tone_voice}
                onChange={handleChange}
                className="border-black/20 focus:border-black focus:ring-0 rounded-md"
              />
            </div>

            {/* Submit */}
            <Button
              type="submit"
              disabled={loading}
              className="w-full bg-black text-white hover:bg-neutral-800 transition-all rounded-md"
            >
              {loading ? "Saving..." : "Save Campaign"}
            </Button>

          </form>
        </CardContent>
      </Card>
    </motion.div>
  );
}
