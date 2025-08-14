import { Toaster } from "sonner";
import CampaignForm from "./components/CampaignForm";

export default function App() {
  return (
    <>
      <Toaster position="top-center" richColors />
      <CampaignForm />
    </>
  );
}
