"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { uploadImage, startProtection } from "@/lib/api";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { UploadBox } from "@/components/upload/UploadBox";
import { ProtectionToggles } from "@/components/upload/ProtectionToggles";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Shield, Loader2 } from "lucide-react";
import { motion } from "framer-motion";

export default function UploadPage() {
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [ownerName, setOwnerName] = useState("");
  
  const [options, setOptions] = useState({
    fawkes: true,
    photoguard: true,
    watermark: true,
    c2pa: true,
    fawkes_mode: "mid" as "low" | "mid" | "high",
    photoguard_mode: "high" as "low" | "high",
    watermark_strength: 50,
  });

  const handleFileSelect = (selectedFile: File) => {
    setFile(selectedFile);
    const reader = new FileReader();
    reader.onload = () => setPreview(reader.result as string);
    reader.readAsDataURL(selectedFile);
  };

  const handleProtect = async () => {
    if (!file || !ownerName.trim()) {
      alert("Please select an image and enter your name");
      return;
    }

    try {
      setLoading(true);

      // Upload image
      console.log("Uploading image...");
      const uploadResult = await uploadImage(file, {
        ...options,
        owner_name: ownerName,
      });
      console.log("Upload successful:", uploadResult);

      // Start protection
      console.log("Starting protection for job:", uploadResult.job_id);
      await startProtection(uploadResult.job_id, {
        ...options,
        owner_name: ownerName,
      });
      console.log("Protection started successfully");

      // Redirect to processing page
      router.push(`/processing/${uploadResult.job_id}`);
    } catch (error: any) {
      console.error("Error details:", error);
      console.error("Error response:", error.response?.data);
      const errorMessage = error.response?.data?.error || error.message || "Unknown error";
      alert(`Failed to start protection: ${errorMessage}\n\nCheck console for details.`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      
      <main className="flex-1 pt-24 pb-16">
        <div className="container mx-auto px-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Header */}
            <div className="text-center mb-12">
              <h1 className="text-4xl md:text-5xl font-bold mb-4">
                Protect Your Image
              </h1>
              <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
                Upload your image and configure protection layers. We'll apply AI-resistant safeguards to prevent unauthorized usage.
              </p>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 max-w-6xl mx-auto">
              {/* Upload Section */}
              <Card>
                <CardHeader>
                  <CardTitle>Upload Image</CardTitle>
                  <CardDescription>
                    Drag and drop or click to select an image file
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  <UploadBox onFileSelect={handleFileSelect} preview={preview} />
                  
                  {/* Owner Name Input */}
                  <div>
                    <label className="block text-sm font-medium mb-2">
                      Your Name (for ownership verification)
                    </label>
                    <input
                      type="text"
                      value={ownerName}
                      onChange={(e) => setOwnerName(e.target.value)}
                      placeholder="Enter your full name"
                      className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                    />
                  </div>
                </CardContent>
              </Card>

              {/* Protection Options */}
              <Card>
                <CardHeader>
                  <CardTitle>Protection Layers</CardTitle>
                  <CardDescription>
                    Choose which protection methods to apply
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <ProtectionToggles options={options} setOptions={setOptions} />
                </CardContent>
              </Card>
            </div>

            {/* Submit Button */}
            <div className="flex justify-center mt-8">
              <Button
                size="lg"
                onClick={handleProtect}
                disabled={!file || !ownerName.trim() || loading}
                className="text-lg px-12"
              >
                {loading ? (
                  <>
                    <Loader2 className="mr-2 w-5 h-5 animate-spin" />
                    Processing...
                  </>
                ) : (
                  <>
                    <Shield className="mr-2 w-5 h-5" />
                    Protect Image
                  </>
                )}
              </Button>
            </div>
          </motion.div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
