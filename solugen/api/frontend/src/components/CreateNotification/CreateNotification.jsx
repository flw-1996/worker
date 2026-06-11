import { Notification } from '@eds/vanilla';

// 封装通知创建函数
const CreateNotification = ({
  title,
  description,
  icon = 'icon-check',
  stripeColor = 'green',
  action = () => {},
  ...prop
}) => {
  const notification = new Notification({
    title,
    description,
    icon,
    stripeColor,
    action,
    ...prop
  });
  
  notification.init();
  return notification;
};

// 使用示例
// const myNotification = CreateNotification({
//   title: '通知标题',
//   description: '成功或确认消息',
//   action: () => { console.log('点击动态通知时显示的控制台日志'); },
// });

export default CreateNotification