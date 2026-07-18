def classify_route(hops):
    total_hops = len(hops)

    for hop in hops:

        org = (hop.organization or "").lower()

        # Local Router
        if hop.hop == 1 and hop.is_private:
            hop.classification = "Local Gateway"

        # Private ISP Router
        elif hop.is_private:
            hop.classification = "Private Backbone"

        # Google
        elif "google" in org:
            if hop.hop == total_hops:
                hop.classification = "Destination"

            elif hop.hop >= total_hops - 1:
                hop.classification = "Google Backbone"

            else:
                hop.classification = "Google Edge"

        # Cloudflare
        elif "cloudflare" in org:
            hop.classification = "Cloudflare Edge"

        # AWS
        elif "amazon" in org or "aws" in org:
            hop.classification = "AWS"

        # Azure
        elif "microsoft" in org:
            hop.classification = "Azure"

        # ISP
        elif "zess" in org:
            if hop.hop == 2:
                hop.classification = "ISP Edge"

            else:
                hop.classification = "ISP Core"

        else:
            hop.classification = "Unknown"