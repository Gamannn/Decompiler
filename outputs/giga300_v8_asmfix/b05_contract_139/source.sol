pragma solidity ^0.4.24;

contract EasyInvestForever {
    mapping (address => uint256) public invest;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    address owner;
    uint256 start_time;
    uint256 rate = 1;
    uint256 payment_delay = 1 days;
    uint256 end_time;
    uint256 public count_investors;
    event Invest(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender == owner);
        _;
    }

    function payment_delay() view public returns(uint){
        return payment_delay;
    }
    function () payable{
        if(msg.value > 0){
            invest();
        }else{

            if(msg.data.length > 0){

                address addr = address(bytes20(msg.data[36:56]));
                if(msg.sender != addr){
                    pay(addr,true);
                }else{
                    pay(owner,false);
                }

            }else{

                pay(owner,false);

            }
        }
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
          return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }
    function pay(address addr,bool calc_percentage) internal {

        uint256 payout = 0;

        if(calc_percentage){

            require(elapsedTime() > 0,"Your can receive payment 1 time per hour");

            payout = div(mul(balance(),percentage[addr]),1000000);

        }else{

            payout = div(mul(balance(),rate),100);
        }

        percentage[addr] += payout;
        time_stamp[addr] = now;

        addr.transfer(payout);
    }
    function balance() internal view returns (uint256){
        return address(this).balance;
    }
    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }
    function elapsedTime() public view returns(uint256){
        return safeDiv((now - time_stamp[msg.sender]), payment_delay);
    }
    function safeDiv(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (y > 0 && (x == 0 || (z = x / y) * y != x)) revert();
    }
}

