"use client";

import { useState, useEffect } from "react";
import { useParams, useRouter } from "next/navigation";
import { downloadProtectedImage, getOriginalImage, getProtectedImage, getMetadata } from "@/lib/api";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { ImageComparison } from "@/components/result/ImageComparison";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Download, BarChart3, Shield } from "lucide-react";
import { motion } from "framer-motion";

export default function ResultPage() {
  const params = useParams();
  const router = useRouter();
  const jobId = params.jobId as string;
  
  const [originalUrl, setOriginalUrl] = useState<string>("");
  const [protectedUrl, setProtectedUrl] = useState<string>("");
  const [metadata, setMetadata] = useState<any>(null);

  useEffect(() => {
    const originalImageUrl = getOriginalImage(jobId);
    const protectedImageUrl = getProtectedImage(jobId);
    
    console.log("Job ID:", jobId);
    console.log("Original URL:", originalImageUrl);
    console.log("Protected URL:", protectedImageUrl);
    
    setOriginalUrl(originalImageUrl);
    setProtectedUrl(protectedImageUrl);
    
    // Fetch metadata
    getMetadata(jobId)
      .then(data => {
        console.log("Metadata:", data);
        setMetadata(data);
      })
      .catch(err => {
        console.error("Metadata error:", err);
      });
  }, [jobId]);

  const handleDownload = async () => {
    try {
      await downloadProtectedImage(jobId);
    } catch (error) {
      console.error("Download failed:", error);
      alert("Failed to download protected image");
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      
      <main className="flex-1 pt-24 pb-16">
        <div className="container mx-auto px-4">
          <motion.div
            className="max-w-6xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Header */}
            <div className="text-center mb-12">
              <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-green-500/10 mb-4">
                <Shield className="w-8 h-8 text-green-500" />
              </div>
              <h1 className="text-4xl md:text-5xl font-bold mb-4">
                Your Image is Protected!
              </h1>
              <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
                Multi-layer AI-resistant safeguards have been successfully applied. Compare the before and after below.
              </p>
            </div>

            {/* Comparison */}
            <Card className="mb-8">
              <CardHeader>
                <CardTitle>Before & After Comparison</CardTitle>
                <CardDescription>
                  Drag the slider to compare original and protected images
                </CardDescription>
              </CardHeader>
              <CardContent>
                {originalUrl && protectedUrl && (
                  <ImageComparison 
                    originalUrl={originalUrl}
                    protectedUrl={protectedUrl}
                  />
                )}
              </CardContent>
            </Card>

            {/* Action Buttons */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
              <Button size="lg" onClick={handleDownload} className="w-full">
                <Download className="mr-2 w-5 h-5" />
                Download Protected Image
              </Button>
              <Button 
                size="lg" 
                variant="outline" 
                onClick={() => router.push(`/analyze/${jobId}`)}
                className="w-full"
              >
                <BarChart3 className="mr-2 w-5 h-5" />
                View Analysis
              </Button>
              <Button 
                size="lg" 
                variant="outline" 
                onClick={() => router.push("/upload")}
                className="w-full"
              >
                Protect Another Image
              </Button>
            </div>

            {/* Metadata */}
            {metadata && (
              <Card>
                <CardHeader>
                  <CardTitle>Protection Metadata</CardTitle>
                  <CardDescription>
                    Cryptographic proof of ownership and applied protections
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <pre className="bg-muted p-4 rounded-lg text-xs overflow-x-auto">
                    {JSON.stringify(metadata, null, 2)}
                  </pre>
                </CardContent>
              </Card>
            )}
          </motion.div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
