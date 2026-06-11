// import React, { useState, useRef } from "react";
// import { changePass } from "@/servers/api/index";
// import { useTranslation } from "react-i18next";
// import { Modal, CreateNotification } from "@/components";
// import { Button, Input, Select } from "@dsi/react-eds";
// import { assignIn, cloneDeep } from "lodash";
// import DesignForm, { FormItem } from "@/components/DesignForm/DesignForm";
// import { useCommonStore } from "#/useCommonStore";
// function SysTheme() {
//   const { t } = useTranslation();
//   const { userId } = useCommonStore();
//   const configFormRef = useRef();
//   const validationRules = {
//     oldPassword: [
//       {
//         validate: (value) => !!value,
//         message: t("emptyTip"),
//       },
//     ],
//     newPassword: [
//       {
//         validate: (value) => !!value,
//         message: t("emptyTip"),
//       },
//     ],
//     repeatPassword: [
//       {
//         validate: (value) => !!value,
//         message: t("emptyTip"),
//       },
//     ],
//   };
//   let [model, setModel] = useState({
//     show: false,
//     loading: false,
//     params: {
//       oldPassword: "",
//       newPassword: "",
//       repeatPassword: "",
//     },
//   });
//   const onEditFn = () => {
//     setModel({
//       ...model,
//       show: true,
//     });
//   };

//   const onCancelFn = () => {
//     setModel({
//       show: false,
//       loading: false,
//       params: {
//         oldPassword: "",
//         newPassword: "",
//         repeatPassword: "",
//       },
//     });
//   };

//   const onSubmitFn = async () => {
//     const { isValid } = await configFormRef.current?.validateFields();
//     if (isValid) {
//       const params = cloneDeep(
//         assignIn({}, model.params, configFormRef.current?.getFieldsValue())
//       );
//       if (params.newPassword !== params.repeatPassword) {
//         CreateNotification({
//           title: "Info",
//           description: t("repeatPasswordTip"),
//           stripeColor: "orange",
//           timeout: 5000, // 5 seconds
//         });
//         return;
//       } else {
//         changePass({
//           id: userId,
//           password: params.oldPassword,
//           newPass: params.newPassword,
//         }).then((res) => {
//             setModel({ ...model, loading: true });
//             if (res && res.code === 200) {
//               CreateNotification({
//                 title: "Success",
//                 icon: "icon-check",
//                 stripeColor: "green",
//                 timeout: 5000, // 5 seconds
//               });
//               onCancelFn();
//             } else {
//               setModel({ ...model, loading: false });
//             }
//         });
//       }
//     }
//   };
//   return (
//     <div className="item setting-tools" style={{display:"flex",justifyContent: "center",marginTop: "20px"}}>
//       <div className="center">
//         <a onClick={onEditFn} style={{color:"white"}}>{t("changePassword")}</a>
//       </div>
//       <Modal
//         isShow={model.show}
//         title={t("changePassword")}
//         loading={model.loading}
//         style={{ width: "600px" }}
//         content={
//           <DesignForm
//             ref={configFormRef}
//             validationRules={validationRules}
//             className="row"
//           >
//             <FormItem
//               label={t("oldPassword")}
//               name="oldPassword"
//               span="sm-12 p-sm"
//             >
//               <Input type="password" required placeholder={t("inputTip")} />
//             </FormItem>
//             <FormItem
//               label={t("newPassword")}
//               name="newPassword"
//               span="sm-12 p-sm"
//             >
//               <Input type="password" required placeholder={t("inputTip")} />
//             </FormItem>
//             <FormItem
//               label={t("repeatPassword")}
//               name="repeatPassword"
//               span="sm-12 p-sm"
//             >
//               <Input type="password" required placeholder={t("inputTip")} />
//             </FormItem>
//           </DesignForm>
//         }
//         onCancel={onCancelFn}
//         onSubmit={onSubmitFn}
//       ></Modal>
//     </div>
//   );
// }

// export default SysTheme;
