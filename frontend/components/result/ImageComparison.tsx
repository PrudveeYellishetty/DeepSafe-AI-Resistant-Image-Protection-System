"use client";

interface ImageComparisonProps {
  originalUrl: string;
  protectedUrl: string;
}

export function ImageComparison({ originalUrl, protectedUrl }: ImageComparisonProps) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      {/* Original Image */}
      <div className="space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-semibold">Original Image</h3>
          <span className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-sm font-medium">
            Before
          </span>
        </div>
        <div className="relative rounded-lg overflow-hidden shadow-lg border-2 border-gray-200 bg-gray-50">
          <img
            src={originalUrl}
            alt="Original"
            className="w-full h-auto object-contain"
          />
        </div>
      </div>

      {/* Protected Image */}
      <div className="space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-semibold">Protected Image</h3>
          <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm font-medium">
            After
          </span>
        </div>
        <div className="relative rounded-lg overflow-hidden shadow-lg border-2 border-green-200 bg-gray-50">
          <img
            src={protectedUrl}
            alt="Protected"
            className="w-full h-auto object-contain"
          />
        </div>
      </div>
    </div>
  );
}
