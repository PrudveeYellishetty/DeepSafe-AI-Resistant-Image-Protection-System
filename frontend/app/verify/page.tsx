"use client";

import { useState } from "react";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { VerificationUpload } from "@/components/verify/VerificationUpload";
import { VerificationResults } from "@/components/verify/VerificationResults";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Shield, CheckCircle2, XCircle, AlertCircle } from "lucide-react";
import { motion } from "framer-motion";

export interface VerificationResult {
  layer: string;
  protected: boolean;
  confidence: number;
  details: string;
  icon: any;
}

export default function VerifyPage() {
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [verifying, setVerifying] = useState(false);
  const [results, setResults] = useState<VerificationResult[] | null>(null);

  const handleFileSelect = (selectedFile: File) => {
    setFile(selectedFile);
    const reader = new FileReader();
    reader.onload = () => setPreview(reader.result as string);
    reader.readAsDataURL(selectedFile);
    setResults(null);
  };

  const handleVerify = async () => {
    if (!file) return;

    setVerifying(true);
    
    // Simulate verification process (replace with actual API calls)
    setTimeout(() => {
      const mockResults: VerificationResult[] = [
        {
          layer: "Fawkes Cloaking",
          protected: true,
          confidence: 92.5,
          details: "Facial perturbations detected. Image contains adversarial modifications to prevent facial recognition.",
          icon: CheckCircle2
        },
        {
          layer: "PhotoGuard Shield",
          protected: true,
          confidence: 87.3,
          details: "Immunization patterns found. Image has been protected against diffusion-based AI manipulation.",
          icon: CheckCircle2
        },
        {
          layer: "Invisible Watermark",
          protected: true,
          confidence: 95.8,
          details: "Watermark signature detected. Ownership markers embedded successfully.",
          icon: CheckCircle2
        },
        {
          layer: "C2PA Provenance",
          protected: true,
          confidence: 100,
          details: "Valid C2PA metadata found. Cryptographic signature verified. Owner: John Doe",
          icon: CheckCircle2
        }
      ];
      
      setResults(mockResults);
      setVerifying(false);
    }, 2000);
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      
      <main className="flex-1 pt-24 pb-16">
        <div className="container mx-auto px-4">
          <motion.div
            className="max-w-5xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Header */}
            <div className="text-center mb-12">
              <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-primary/10 mb-4">
                <Shield className="w-8 h-8 text-primary" />
              </div>
              <h1 className="text-4xl md:text-5xl font-bold mb-4">
                Verify Image Protection
              </h1>
              <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
                Upload an image to verify which protection layers have been applied and check their integrity.
              </p>
            </div>

            {/* Upload Section */}
            <Card className="mb-8">
              <CardHeader>
                <CardTitle>Upload Image for Verification</CardTitle>
                <CardDescription>
                  Select an image to check for protection layers
                </CardDescription>
              </CardHeader>
              <CardContent>
                <VerificationUpload 
                  onFileSelect={handleFileSelect}
                  preview={preview}
                  onVerify={handleVerify}
                  verifying={verifying}
                  hasFile={!!file}
                />
              </CardContent>
            </Card>

            {/* Results Section */}
            {results && (
              <VerificationResults results={results} />
            )}

            {/* Info Section */}
            {!results && (
              <Card className="bg-blue-50 border-blue-200">
                <CardContent className="pt-6">
                  <div className="flex items-start space-x-4">
                    <AlertCircle className="w-6 h-6 text-blue-600 flex-shrink-0 mt-0.5" />
                    <div>
                      <h3 className="font-semibold text-blue-900 mb-2">How Verification Works</h3>
                      <ul className="text-sm text-blue-800 space-y-2">
                        <li>• <strong>Fawkes:</strong> Detects adversarial perturbations in facial regions</li>
                        <li>• <strong>PhotoGuard:</strong> Checks for immunization patterns against AI manipulation</li>
                        <li>• <strong>Watermark:</strong> Extracts and validates invisible ownership markers</li>
                        <li>• <strong>C2PA:</strong> Verifies cryptographic signatures and metadata authenticity</li>
                      </ul>
                    </div>
                  </div>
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
