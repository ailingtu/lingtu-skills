# LINGTU AI OpenAPI capability catalog

Bundled discovery snapshot for offline use only.

- API version: `1.18.0`
- Last updated: `2026-12-01`
- Operation index: <https://ailingtu.com/en/openapi/operations/index.json>
- Source project: `www.ailingtu/data/openapi.ts`
- Human documentation: <https://ailingtu.com/openapi> (EN: <https://ailingtu.com/en/openapi>, PT: <https://ailingtu.com/pt/openapi>)
- Canonical schema: <https://ailingtu.com/openapi.json>
- Plan prerequisite: protected API calls require a Basic plan or higher API Key; the Free plan has 0 req/min and no OpenAPI access.

When network access is available, use the current public operation index and focused operation documents instead of relying on this snapshot.

## Workflows

- [Commerce publishing](https://ailingtu.com/en/openapi/workflows/commerce-publishing.md)
- [Non commerce publishing](https://ailingtu.com/en/openapi/workflows/non-commerce-publishing.md)
- [Comment management](https://ailingtu.com/en/openapi/workflows/comment-management.md)
- [Creator authorization](https://ailingtu.com/en/openapi/workflows/creator-authorization.md)
- [Commerce video](https://ailingtu.com/en/openapi/workflows/commerce-video.md)
- [Commerce photo](https://ailingtu.com/en/openapi/workflows/commerce-photo.md)

## Commerce Publishing (36)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `getCreatorPost` | GET | `/openapi/creatorPost/detail` | Get publishing task details |
| `listTikTokShopProducts` | GET | `/openapi/tiktokshop/creatorAccount/product/listByShop` | List shop products |
| `searchCreatorAffiliateOrders` | POST | `/openapi/tiktokshop/creatorAccount/affiliateOrders/search` | Search TikTok Shop affiliate orders |
| `searchTikTokBusinessLocations` | GET | `/openapi/tiktok/creatorAccount/location/search` | Search TikTok Business locations |
| `getTikTokPublishConfig` | GET | `/openapi/tiktok/creatorAccount/publishConfig` | Get TikTok publishing settings |
| `listTikTokBusinessTrendingMusic` | GET | `/openapi/tiktok/creatorAccount/music/trending` | List TikTok Business trending music |
| `setCreatorAccountTags` | POST | `/openapi/creatorAccount/setTags` | Set creator account tags |
| `revokeCreatorAccount` | POST | `/openapi/creatorAccount/revoke` | Revoke creator authorization |
| `syncCreatorAccount` | POST | `/openapi/creatorAccount/sync` | Sync creator profile |
| `unfavoriteTikTokShopMusic` | POST | `/openapi/tiktokshop/music/unfavorite` | Remove from LINGTU music favorites |
| `favoriteTikTokShopMusic` | POST | `/openapi/tiktokshop/music/favorite` | Add to LINGTU music favorites |
| `listTikTokShopFavoriteMusic` | GET | `/openapi/tiktokshop/music/favorites` | List LINGTU music favorites |
| `createTikTokShopAuthorizationUrl` | GET | `/openapi/tiktokshop/creatorAccount/authorizeUrl` | Create a TikTok Shop authorization URL |
| `createTikTokBusinessAuthorizationUrl` | GET | `/openapi/tiktok/creatorAccount/authorizeUrl` | Create a TikTok Business authorization URL |
| `createYoutubeAuthorizationUrl` | GET | `/openapi/youtube/creatorAccount/authorizeUrl` | Create a YouTube authorization URL |
| `listYoutubeRegions` | GET | `/openapi/youtube/creatorAccount/regions` | List YouTube content regions |
| `listYoutubeVideoCategories` | GET | `/openapi/youtube/creatorAccount/videoCategories` | List YouTube video categories |
| `getCreatorAccountAuthorizeStatus` | GET | `/openapi/creatorAccount/authorizeStatus` | Get creator authorization status |
| `listCreatorAccounts` | GET | `/openapi/creatorAccount/pageList` | List authorized creators |
| `listTikTokShowcaseProducts` | GET | `/openapi/tiktokshop/creatorAccount/product/listByShowcase` | List showcase products |
| `listTikTokShopSelectionProducts` | GET | `/openapi/tiktokshop/creatorAccount/product/listBySelection` | Search affiliate products |
| `listOpenCollaborationProducts` | GET | `/openapi/tiktokshop/creatorAccount/product/listOpenCollaborationProducts` | Look up open collaboration products |
| `searchOpenCollaborationProducts` | POST | `/openapi/tiktokshop/creatorAccount/product/searchOpenCollaborationProducts` | Search open collaboration products |
| `searchTikTokShopMusic` | GET | `/openapi/tiktokshop/creatorAccount/music/search` | Search TikTok Shop music |
| `addTikTokShowcaseProducts` | POST | `/openapi/tiktokshop/creatorAccount/product/addToShowcase` | Add showcase products |
| `removeTikTokShowcaseProducts` | POST | `/openapi/tiktokshop/creatorAccount/product/removeFromShowcase` | Remove showcase products |
| `moveTikTokShowcaseProductsToTop` | POST | `/openapi/tiktokshop/creatorAccount/product/moveToTopInShowcase` | Move showcase products to top |
| `createCreatorPost` | POST | `/openapi/creatorPost/create` | Create a TikTok publishing task |
| `submitCreatorPost` | POST | `/openapi/creatorPost/submit` | Publish a commerce video immediately |
| `syncCreatorPost` | POST | `/openapi/creatorPost/sync` | Sync a publishing task from the platform |
| `cancelCreatorPost` | POST | `/openapi/creatorPost/cancel` | Cancel a publishing task |
| `updateCreatorPost` | POST | `/openapi/creatorPost/update` | Update a publishing task |
| `listCreatorPosts` | GET | `/openapi/creatorPost/pageList` | List publishing records |
| `searchSellerProducts` | POST | `/openapi/tiktokshop/product/search` | Search shop products |
| `getSellerProductDetail` | GET | `/openapi/tiktokshop/product/detail` | Get shop product detail |
| `createYoutubeCreatorPost` | POST | `/openapi/creatorPost/create` | Create a YouTube publishing task |

## Comment Management (8)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `listTiktokComments` | GET | `/openapi/tiktok/comment/pageList` | List comments of a video |
| `listTiktokCommentReplies` | GET | `/openapi/tiktok/comment/replyPageList` | List replies of a comment |
| `createTiktokComment` | POST | `/openapi/tiktok/comment/create` | Create a comment |
| `createTiktokCommentReply` | POST | `/openapi/tiktok/comment/reply/create` | Reply to a comment |
| `uploadTiktokCommentImage` | POST | `/openapi/tiktok/comment/image/upload` | Upload an image for a comment |
| `likeTiktokComment` | POST | `/openapi/tiktok/comment/like` | Like or unlike a comment |
| `hideTiktokComment` | POST | `/openapi/tiktok/comment/hide` | Hide or unhide a comment |
| `deleteTiktokComment` | POST | `/openapi/tiktok/comment/delete` | Delete a comment |

## Spark Ads (4)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `setSparkAdsAuthorization` | POST | `/openapi/tiktok/sparkAds/authorize/setting` | Enable or disable post ad authorization |
| `extendSparkAdsAuthorization` | POST | `/openapi/tiktok/sparkAds/authorize/extend` | Extend or regenerate an authorization code |
| `getSparkAdsAuthorizationStatus` | GET | `/openapi/tiktok/sparkAds/authorize/status` | Get post authorization status |
| `deleteSparkAdsAuthorization` | POST | `/openapi/tiktok/sparkAds/authorize/delete` | Delete an authorization code |

## File Upload (3)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `createFileUpload` | POST | `/openapi/file/presign` | Create a presigned upload |
| `confirmFileUpload` | POST | `/openapi/file/confirm` | Confirm an uploaded file |
| `uploadTikTokShopVideoCover` | POST | `/openapi/tiktokshop/creatorAccount/photo/upload` | Upload a TikTok Shop video cover |

## Creator Analysis (1)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `fetchTikTokCreatorPosts` | GET | `/openapi/tiktok/influencer/posts` | TikTok creator recent posts |

## Content Data (1)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `fetchPublicVideoData` | POST | `/openapi/material/fetch` | Sync TikTok video data |

## TikTok Shop Analytics (5)

| operationId | Method | Path | Purpose |
|---|---|---|---|
| `listAuthorizedTikTokShopShops` | GET | `/openapi/tiktokshop/listAuthorized` | List authorized TikTok Shop shops |
| `getTikTokShopPerformanceAnalytics` | GET | `/openapi/tiktokshop/analytics/getShopPerformance` | Get shop traffic and sales performance |
| `getTikTokShopPerformancePerHourAnalytics` | GET | `/openapi/tiktokshop/analytics/getShopPerformancePerHour` | Get hourly shop traffic |
| `listTikTokShopProductPerformanceAnalytics` | GET | `/openapi/tiktokshop/analytics/productPerformancePageList` | List product performance for a shop |
| `getTikTokShopProductPerformanceDetailAnalytics` | GET | `/openapi/tiktokshop/analytics/productPerformanceDetail` | Get details for one product |

## Shared contract facts

- Production API base URL: `https://api.ailingtu.com`.
- Protected operations use the `x-api-key` request header.
- JSON calls succeed only when the HTTP status is successful and the response body satisfies the documented success contract, currently `code === 0` for the shared response envelope.
- Keep API keys on the server; never place them in browser code, logs, or public files.
- Retry guidance and exceptions must be taken from the current focused operation document.
- TikTok Shop proxy endpoints only forward requests; upstream errors come from TikTok Shop. For official platform troubleshooting, see the TikTok Shop TTS Open Toolkit CLI: <https://partner.tiktokshop.com/docv2/page/tts-open-toolkit-cli>.
