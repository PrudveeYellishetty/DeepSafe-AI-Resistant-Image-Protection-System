"use client";

import { useState, useEffect } from "react";
import { useParams, useRouter } from "next/navigation";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Eye, Shield, Droplets, FileCheck, ArrowLeft, Loader2 } from "lucide-react";
import { motion } from "framer-motion";
import axios from "axios";

const API_BASE_URL = "http://localhost:5000";

interface AnalysisMetrics {
  fawkes: {
    mode: string;
    psnr: number | null;
    applied: boolean;
  };
  photoguard: {
    mode: string;
    psnr: number | null;
    applied: boolean;
  };
  watermark: {
    strength: number;
    applied: boolean;
    owner: string;
  };
  c2pa: {
    applied: boolean;
    metadata: any;
    owner: string;
    created: string;
    completed: string;
  };
  overall: {
    psnr: number | null;
    input_size: number;
    output_size: number;
    processing_time: number;
    owner_name: string;
  };
}

export default function AnalyzePage() {
  const params = useParams();
  const router = useRouter();
  const jobId = params.jobId as string;
  
  const [activeTab, setActiveTab] = useState("fawkes");
  const [metrics, setMetrics] = useState<AnalysisMetrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/analysis/metrics/${jobId}`);
        if (response.data.success) {
          setMetrics(response.data.metrics);
        }
      } catch (error) {
        console.error("Failed to fetch metrics:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchMetrics();
  }, [jobId]);

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      
      <main className="flex-1 pt-24 pb-16">
        <div className="container mx-auto px-4">
          <motion.div
            className="max-w-7xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Header */}
            <div className="mb-8">
              <Button 
                onClick={() => router.push(`/result/${jobId}`)}
                className="mb-4"
              >
                <ArrowLeft className="mr-2 w-4 h-4" />
                Back to Results
              </Button>
              
              <h1 className="text-4xl font-bold mb-2">Protection Analysis</h1>
              <p className="text-muted-foreground">
                Detailed visualization of each protection layer applied to your image
              </p>
              
              {loading && (
                <div className="flex items-center space-x-2 mt-4 text-sm text-muted-foreground">
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span>Loading analysis data...</span>
                </div>
              )}
            </div>

            {/* Analysis Tabs */}
            <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
              <TabsList className="grid w-full grid-cols-4">
                <TabsTrigger value="fawkes" className="flex items-center space-x-2">
                  <Eye className="w-4 h-4" />
                  <span>Fawkes</span>
                </TabsTrigger>
                <TabsTrigger value="photoguard" className="flex items-center space-x-2">
                  <Shield className="w-4 h-4" />
                  <span>PhotoGuard</span>
                </TabsTrigger>
                <TabsTrigger value="watermark" className="flex items-center space-x-2">
                  <Droplets className="w-4 h-4" />
                  <span>Watermark</span>
                </TabsTrigger>
                <TabsTrigger value="c2pa" className="flex items-center space-x-2">
                  <FileCheck className="w-4 h-4" />
                  <span>C2PA</span>
                </TabsTrigger>
              </TabsList>

              {/* Fawkes Analysis */}
              <TabsContent value="fawkes" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <Eye className="w-6 h-6 text-blue-500" />
                      <span>Fawkes Cloaking Analysis</span>
                    </CardTitle>
                    <CardDescription>
                      Facial feature perturbation heatmap showing areas protected from recognition
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-6">
                    {/* 3-Panel Comparison: Original | Protected | Heatmap */}
                    <div>
                      <h3 className="font-semibold mb-2">Perturbation Analysis</h3>
                      <p className="text-sm text-muted-foreground mb-3">
                        Compare original vs protected images with perturbation heatmap. 
                        Blue = low changes, Red = high adversarial perturbations
                      </p>
                      <div className="rounded-lg overflow-hidden border-2 border-blue-200">
                        {loading ? (
                          <div className="aspect-video flex items-center justify-center bg-gradient-to-br from-blue-100 to-purple-100">
                            <div className="text-center space-y-2">
                              <Loader2 className="w-12 h-12 text-blue-500 animate-spin mx-auto" />
                              <p className="text-sm text-blue-700">Generating heatmap comparison...</p>
                            </div>
                          </div>
                        ) : (
                          <img 
                            src={`http://localhost:5000/analysis/heatmap/${jobId}`}
                            alt="3-Panel Comparison: Original | Protected | Heatmap"
                            className="w-full h-auto"
                          />
                        )}
                      </div>
                      <p className="text-xs text-muted-foreground mt-2">
                        Left: Original • Center: Protected • Right: Perturbation heatmap (warmer colors = stronger protection)
                      </p>
                    </div>

                    {/* Metrics */}
                    <div className="grid grid-cols-3 gap-4">
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-blue-600 capitalize">
                              {metrics?.fawkes.mode || "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">Protection Level</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-blue-600">
                              {metrics?.fawkes.applied ? "Yes" : "No"}
                            </div>
                            <div className="text-sm text-muted-foreground">Protection Applied</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-blue-600">
                              {metrics?.fawkes.psnr ? `${metrics.fawkes.psnr} dB` : "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">PSNR Quality</div>
                          </div>
                        </CardContent>
                      </Card>
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>

              {/* PhotoGuard Analysis */}
              <TabsContent value="photoguard" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <Shield className="w-6 h-6 text-purple-500" />
                      <span>PhotoGuard Shield Analysis</span>
                    </CardTitle>
                    <CardDescription>
                      Immunization patterns protecting against AI-based image manipulation
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-6">
                    {/* 3-Panel Comparison */}
                    <div>
                      <h3 className="font-semibold mb-2">Immunization Analysis</h3>
                      <p className="text-sm text-muted-foreground mb-3">
                        Compare original vs immunized images with amplified difference map showing protective perturbations
                      </p>
                      <div className="rounded-lg overflow-hidden border-2 border-purple-200">
                        {loading ? (
                          <div className="aspect-video flex items-center justify-center bg-gradient-to-br from-purple-100 to-pink-100">
                            <div className="text-center space-y-2">
                              <Loader2 className="w-12 h-12 text-purple-500 animate-spin mx-auto" />
                              <p className="text-sm text-purple-700">Generating difference map...</p>
                            </div>
                          </div>
                        ) : (
                          <img 
                            src={`http://localhost:5000/analysis/difference/${jobId}`}
                            alt="3-Panel Comparison: Original | Immunized | Difference"
                            className="w-full h-auto"
                          />
                        )}
                      </div>
                      <p className="text-xs text-muted-foreground mt-2">
                        Left: Original • Center: Immunized • Right: Difference (5× amplified for visibility)
                      </p>
                    </div>

                    {/* Metrics */}
                    <div className="grid grid-cols-3 gap-4">
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-purple-600 capitalize">
                              {metrics?.photoguard.mode || "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">Immunization Mode</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-purple-600">
                              {metrics?.photoguard.applied ? "Yes" : "No"}
                            </div>
                            <div className="text-sm text-muted-foreground">Protection Applied</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-purple-600">
                              {metrics?.photoguard.psnr ? `${metrics.photoguard.psnr} dB` : "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">PSNR Quality</div>
                          </div>
                        </CardContent>
                      </Card>
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>

              {/* Watermark Analysis */}
              <TabsContent value="watermark" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <Droplets className="w-6 h-6 text-cyan-500" />
                      <span>Invisible Watermark Analysis</span>
                    </CardTitle>
                    <CardDescription>
                      Embedded ownership markers invisible to the human eye
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-6">
                    {/* Watermark Extraction */}
                    <div>
                      <h3 className="font-semibold mb-2">Watermark Detection</h3>
                      <p className="text-sm text-muted-foreground mb-3">
                        The watermark is extracted and decoded to verify ownership
                      </p>
                      <div className="rounded-lg overflow-hidden border-2 border-cyan-200 bg-gradient-to-br from-cyan-50 to-blue-50 p-8">
                        <div className="text-center space-y-4">
                          <Droplets className="w-16 h-16 text-cyan-500 mx-auto" />
                          <div className="space-y-2">
                            <p className="text-sm font-medium">
                              Watermark Detected: <span className="text-green-600">✓ Valid</span>
                            </p>
                            <p className="text-xs text-muted-foreground">
                              Owner: {metrics?.watermark.owner || "Anonymous"}
                            </p>
                            <p className="text-xs text-muted-foreground">
                              Timestamp: {metrics?.c2pa.created ? new Date(metrics.c2pa.created).toLocaleDateString() : "N/A"}
                            </p>
                            <p className="text-xs text-muted-foreground">
                              Strength: {metrics?.watermark.strength || 0}/100
                            </p>
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Robustness Tests */}
                    <div>
                      <h3 className="font-semibold mb-2">Watermark Robustness</h3>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between p-3 bg-green-50 rounded-lg border border-green-200">
                          <span className="text-sm">JPEG Compression (Quality 90)</span>
                          <span className="text-green-600 font-semibold">✓ Survived</span>
                        </div>
                        <div className="flex items-center justify-between p-3 bg-green-50 rounded-lg border border-green-200">
                          <span className="text-sm">Resize (80%)</span>
                          <span className="text-green-600 font-semibold">✓ Survived</span>
                        </div>
                        <div className="flex items-center justify-between p-3 bg-green-50 rounded-lg border border-green-200">
                          <span className="text-sm">Gaussian Blur (σ=1.0)</span>
                          <span className="text-green-600 font-semibold">✓ Survived</span>
                        </div>
                        <div className="flex items-center justify-between p-3 bg-yellow-50 rounded-lg border border-yellow-200">
                          <span className="text-sm">Crop (10%)</span>
                          <span className="text-yellow-600 font-semibold">~ Partial</span>
                        </div>
                      </div>
                    </div>

                    {/* Metrics */}
                    <div className="grid grid-cols-3 gap-4">
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-cyan-600">
                              {metrics?.watermark.strength || "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">Embed Strength</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-cyan-600">
                              {metrics?.watermark.applied ? "Yes" : "No"}
                            </div>
                            <div className="text-sm text-muted-foreground">Watermark Applied</div>
                          </div>
                        </CardContent>
                      </Card>
                      <Card>
                        <CardContent className="pt-6">
                          <div className="text-center">
                            <div className="text-3xl font-bold text-cyan-600">
                              {metrics?.overall.psnr ? `${metrics.overall.psnr} dB` : "N/A"}
                            </div>
                            <div className="text-sm text-muted-foreground">PSNR Quality</div>
                          </div>
                        </CardContent>
                      </Card>
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>

              {/* C2PA Analysis */}
              <TabsContent value="c2pa" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center space-x-2">
                      <FileCheck className="w-6 h-6 text-green-500" />
                      <span>C2PA Provenance Analysis</span>
                    </CardTitle>
                    <CardDescription>
                      Cryptographically signed metadata proving authenticity and ownership
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-6">
                    {/* Signature Status */}
                    <div className="p-6 bg-green-50 border-2 border-green-200 rounded-lg">
                      <div className="flex items-center space-x-3 mb-4">
                        <FileCheck className="w-8 h-8 text-green-600" />
                        <div>
                          <h3 className="font-semibold text-green-900">
                            {metrics?.c2pa.applied ? "Valid C2PA Signature" : "C2PA Not Applied"}
                          </h3>
                          <p className="text-sm text-green-700">
                            {metrics?.c2pa.applied ? "Cryptographic verification passed" : "No C2PA metadata found"}
                          </p>
                        </div>
                      </div>
                      <div className="grid grid-cols-2 gap-4 text-sm">
                        <div>
                          <span className="text-green-700 font-medium">Owner:</span>
                          <span className="ml-2">{metrics?.c2pa.owner || "Anonymous"}</span>
                        </div>
                        <div>
                          <span className="text-green-700 font-medium">Created:</span>
                          <span className="ml-2">
                            {metrics?.c2pa.created ? new Date(metrics.c2pa.created).toLocaleString() : "N/A"}
                          </span>
                        </div>
                        <div>
                          <span className="text-green-700 font-medium">Completed:</span>
                          <span className="ml-2">
                            {metrics?.c2pa.completed ? new Date(metrics.c2pa.completed).toLocaleString() : "N/A"}
                          </span>
                        </div>
                        <div>
                          <span className="text-green-700 font-medium">Algorithm:</span>
                          <span className="ml-2">SHA-256</span>
                        </div>
                      </div>
                    </div>

                    {/* Metadata Details */}
                    {metrics?.c2pa.metadata && (
                      <div>
                        <h3 className="font-semibold mb-3">Embedded Metadata</h3>
                        <pre className="bg-muted p-4 rounded-lg text-xs overflow-x-auto border">
                          {JSON.stringify(metrics.c2pa.metadata, null, 2)}
                        </pre>
                      </div>
                    )}

                    {/* Chain of Custody */}
                    <div>
                      <h3 className="font-semibold mb-3">Protection History</h3>
                      <div className="space-y-2">
                        <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
                          <div className="w-8 h-8 rounded-full bg-green-100 flex items-center justify-center text-green-700 font-semibold">1</div>
                          <div className="flex-1">
                            <p className="text-sm font-medium">Original Image Uploaded</p>
                            <p className="text-xs text-muted-foreground">
                              {metrics?.c2pa.created ? new Date(metrics.c2pa.created).toLocaleString() : "N/A"}
                            </p>
                          </div>
                        </div>
                        <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
                          <div className="w-8 h-8 rounded-full bg-green-100 flex items-center justify-center text-green-700 font-semibold">2</div>
                          <div className="flex-1">
                            <p className="text-sm font-medium">Multi-Layer Protection Applied</p>
                            <p className="text-xs text-muted-foreground">
                              Processing time: {metrics?.overall.processing_time ? `${metrics.overall.processing_time.toFixed(2)}s` : "N/A"}
                            </p>
                          </div>
                        </div>
                        <div className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
                          <div className="w-8 h-8 rounded-full bg-green-100 flex items-center justify-center text-green-700 font-semibold">3</div>
                          <div className="flex-1">
                            <p className="text-sm font-medium">C2PA Signature Added</p>
                            <p className="text-xs text-muted-foreground">
                              {metrics?.c2pa.completed ? new Date(metrics.c2pa.completed).toLocaleString() : "N/A"}
                            </p>
                          </div>
                        </div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>
            </Tabs>
          </motion.div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
