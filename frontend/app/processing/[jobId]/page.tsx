"use client";

import { useEffect, useState } from "react";
import { useRouter, useParams } from "next/navigation";
import { getProgress } from "@/lib/api";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { ProcessingTimeline } from "@/components/processing/ProcessingTimeline";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Loader2, CheckCircle2 } from "lucide-react";
import { motion } from "framer-motion";
import type { ProgressStatus } from "@/lib/api";

export default function ProcessingPage() {
  const router = useRouter();
  const params = useParams();
  const jobId = params.jobId as string;
  
  const [status, setStatus] = useState<ProgressStatus | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const pollProgress = async () => {
      try {
        const data = await getProgress(jobId);
        setStatus(data);
        
        if (data.status === "completed") {
          // Redirect to result page after 2 seconds
          setTimeout(() => {
            router.push(`/result/${jobId}`);
          }, 2000);
        } else if (data.status === "error") {
          setError("Protection failed. Please try again.");
        }
      } catch (err) {
        setError("Failed to fetch progress. Please try again.");
        console.error(err);
      }
    };

    // Initial fetch
    pollProgress();
    
    // Poll every second
    const interval = setInterval(pollProgress, 1000);
    
    return () => clearInterval(interval);
  }, [jobId, router]);

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      
      <main className="flex-1 pt-24 pb-16">
        <div className="container mx-auto px-4">
          <motion.div
            className="max-w-4xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Header */}
            <div className="text-center mb-12">
              <h1 className="text-4xl md:text-5xl font-bold mb-4">
                {status?.status === "completed" ? "Protection Complete!" : "Protecting Your Image"}
              </h1>
              <p className="text-lg text-muted-foreground">
                {status?.status === "completed" 
                  ? "Your image has been successfully protected. Redirecting..."
                  : "Applying multi-layer AI-resistant safeguards..."
                }
              </p>
            </div>

            {/* Progress Card */}
            <Card className="mb-8">
              <CardHeader>
                <CardTitle className="flex items-center justify-between">
                  <span>Processing Progress</span>
                  {status?.status === "completed" && (
                    <CheckCircle2 className="w-6 h-6 text-green-500" />
                  )}
                  {status?.status === "running" && (
                    <Loader2 className="w-6 h-6 animate-spin text-primary" />
                  )}
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {/* Progress Bar */}
                <div>
                  <div className="flex justify-between text-sm mb-2">
                    <span className="font-medium">{status?.stage || "Initializing..."}</span>
                    <span className="text-muted-foreground">{status?.progress || 0}%</span>
                  </div>
                  <Progress value={status?.progress || 0} className="h-2" />
                </div>

                {/* PSNR Metric */}
                {status?.psnr && (
                  <div className="flex justify-between items-center p-3 bg-muted rounded-lg">
                    <span className="text-sm font-medium">Image Quality (PSNR)</span>
                    <span className="text-lg font-bold text-primary">{status.psnr.toFixed(2)} dB</span>
                  </div>
                )}

                {/* Processing Time */}
                {status?.started_at && (
                  <div className="flex justify-between items-center text-sm">
                    <span className="text-muted-foreground">Processing Time</span>
                    <span className="font-medium">
                      {status.completed_at 
                        ? `${((new Date(status.completed_at).getTime() - new Date(status.started_at).getTime()) / 1000).toFixed(1)}s`
                        : `${((Date.now() - new Date(status.started_at).getTime()) / 1000).toFixed(1)}s`
                      }
                    </span>
                  </div>
                )}

                {/* Error */}
                {error && (
                  <div className="p-3 bg-destructive/10 border border-destructive rounded-lg text-destructive text-sm">
                    {error}
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Timeline */}
            {status && <ProcessingTimeline status={status} />}
          </motion.div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
