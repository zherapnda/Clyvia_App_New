# Map API Setup Guide

## Current Implementation

Your map is currently using **Leaflet + OpenStreetMap**, which is **completely free** and requires **no API keys**. This is perfect for development and demo purposes.

## Features Currently Working

✅ Interactive map with zoom and pan  
✅ Restaurant markers with color coding (green/yellow/red for safety)  
✅ Click markers to see restaurant details  
✅ Search functionality (filters demo restaurants)  
✅ User location detection  
✅ Restaurant cards with safety scores  

## Adding Real Restaurant Data

If you want to use real restaurant data from APIs, here are your options:

### Option 1: Foursquare Places API (Recommended - Most Generous Free Tier)

**Free Tier:** 50,000 API calls per day

1. **Get API Key:**
   - Go to https://developer.foursquare.com/
   - Sign up for a free account
   - Create a new app
   - Copy your API key

2. **Update the code:**
   - Edit `src/lib/restaurantData.ts`
   - Uncomment and update the `searchRestaurants` function
   - Add your API key

```typescript
export const searchRestaurants = async (
  query: string,
  location: { lat: number; lng: number },
  radius: number = 5000
): Promise<Restaurant[]> => {
  const response = await fetch(
    `https://api.foursquare.com/v3/places/search?query=${query}&ll=${location.lat},${location.lng}&radius=${radius}`,
    {
      headers: {
        'Authorization': 'YOUR_FOURSQUARE_API_KEY'
      }
    }
  );
  const data = await response.json();
  // Transform Foursquare data to Restaurant format
  return data.results.map(/* transform data */);
};
```

### Option 2: Yelp Fusion API

**Free Tier:** 5,000 API calls per day

1. **Get API Key:**
   - Go to https://www.yelp.com/developers
   - Create a developer account
   - Create an app
   - Get your API key

2. **Update the code:**
   - Similar to Foursquare, update `searchRestaurants` function
   - Use Yelp's API endpoint

### Option 3: Google Places API

**Free Tier:** $200/month credit (very generous)

1. **Get API Key:**
   - Go to https://console.cloud.google.com/
   - Create a project
   - Enable Places API
   - Create API key
   - Restrict the key to Places API only (for security)

2. **Update the code:**
   - Use Google Places API endpoints
   - Requires billing account (but $200 free credit)

## Environment Variables

For security, store API keys in environment variables:

1. Create `.env` file in project root:
```env
VITE_FOURSQUARE_API_KEY=your_key_here
VITE_YELP_API_KEY=your_key_here
VITE_GOOGLE_MAPS_API_KEY=your_key_here
```

2. Use in code:
```typescript
const apiKey = import.meta.env.VITE_FOURSQUARE_API_KEY;
```

3. Add `.env` to `.gitignore` (already done)

## Current Demo Data

The app currently uses demo restaurant data in `src/lib/restaurantData.ts`. This includes:
- 6 sample restaurants
- Safety scores, ratings, and inspection data
- Different safety statuses (safe/caution/unsafe)

## Map Provider Options

### Current: OpenStreetMap (Free, No API Key)
- ✅ No API key needed
- ✅ Completely free
- ✅ Good for development
- ⚠️ May have usage limits for high traffic

### Alternative: Mapbox (Free Tier Available)
**Free Tier:** 50,000 map loads/month

1. **Get API Key:**
   - Go to https://account.mapbox.com/
   - Sign up for free account
   - Get your access token

2. **Update `InteractiveMap.tsx`:**
```typescript
<TileLayer
  attribution='&copy; <a href="https://www.mapbox.com/about/maps/">Mapbox</a>'
  url={`https://api.mapbox.com/styles/v1/mapbox/streets-v11/tiles/{z}/{x}/{y}?access_token=${mapboxToken}`}
/>
```

### Alternative: Google Maps (Requires API Key)
**Free Tier:** $200/month credit

1. Enable Maps JavaScript API in Google Cloud Console
2. Get API key
3. Use `@react-google-maps/api` package instead of Leaflet

## Testing

1. **Test with demo data:**
   - Current implementation works immediately
   - No setup needed

2. **Test with real API:**
   - Add your API key
   - Update `searchRestaurants` function
   - Test search functionality

## Troubleshooting

### Map not showing
- Check browser console for errors
- Ensure Leaflet CSS is loaded
- Check network tab for tile loading

### Markers not appearing
- Check restaurant data format
- Verify coordinates are valid [lat, lng]
- Check marker icon paths

### API errors
- Verify API key is correct
- Check API quota/limits
- Review API documentation for endpoint changes

## Need Help?

- Leaflet Docs: https://leafletjs.com/
- Foursquare API: https://developer.foursquare.com/docs
- Yelp API: https://www.yelp.com/developers/documentation/v3
- Google Places: https://developers.google.com/maps/documentation/places


