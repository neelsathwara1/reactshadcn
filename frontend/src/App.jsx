import { Toaster } from "sonner";
import CampaignForm from "./components/CampaignFormMinimal";

export default function App() {
  return (
    <>
      <Toaster position="top-center" richColors />
      <CampaignForm />
    </>
  );
}
