"use client";

import { useCallback } from "react";
import { useDropzone } from "react-dropzone";
import { Upload, Image as ImageIcon, Shield, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";

interface VerificationUploadProps {
  onFileSelect: (file: File) => void;
  preview: string | null;
  onVerify: () => void;
  verifying: boolean;
  hasFile: boolean;
}

export function VerificationUpload({ onFileSelect, preview, onVerify, verifying, hasFile }: VerificationUploadProps) {
  const onDrop = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles.length > 0) {
      onFileSelect(acceptedFiles[0]);
    }
  }, [onFileSelect]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.png', '.jpg', '.jpeg', '.webp']
    },
    maxFiles: 1,
  });

  return (
    <div className="space-y-4">
      {/* Dropzone */}
      <div
        {...getRootProps()}
        className={`
          border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-all
          ${isDragActive ? 'border-primary bg-primary/5 scale-105' : 'border-muted-foreground/25 hover:border-primary/50'}
          ${preview ? 'min-h-[300px]' : 'min-h-[250px]'}
        `}
      >
        <input {...getInputProps()} />
        
        {preview ? (
          <div className="space-y-4">
            <img
              src={preview}
              alt="Preview"
              className="max-h-[200px] mx-auto rounded-lg shadow-lg"
            />
            <p className="text-sm text-muted-foreground">
              Click or drag to replace image
            </p>
          </div>
        ) : (
          <div className="flex flex-col items-center space-y-4">
            {isDragActive ? (
              <>
                <Upload className="w-16 h-16 text-primary animate-bounce" />
                <p className="text-lg font-medium text-primary">Drop image here...</p>
              </>
            ) : (
              <>
                <ImageIcon className="w-16 h-16 text-muted-foreground" />
                <div>
                  <p className="text-lg font-medium">Drag & drop an image here</p>
                  <p className="text-sm text-muted-foreground mt-1">
                    or click to browse files
                  </p>
                </div>
                <p className="text-xs text-muted-foreground">
                  Supports: PNG, JPG, JPEG, WEBP
                </p>
              </>
            )}
          </div>
        )}
      </div>

      {/* Verify Button */}
      {hasFile && (
        <Button
          onClick={onVerify}
          disabled={verifying}
          className="w-full"
          size="lg"
        >
          {verifying ? (
            <>
              <Loader2 className="mr-2 w-5 h-5 animate-spin" />
              Verifying Protection Layers...
            </>
          ) : (
            <>
              <Shield className="mr-2 w-5 h-5" />
              Verify Protection
            </>
          )}
        </Button>
      )}
    </div>
  );
}
