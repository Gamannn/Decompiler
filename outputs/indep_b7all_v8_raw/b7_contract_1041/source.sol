pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract GameContract {
    using SafeMath for uint256;
    address public owner;
    bool public stop;
    address public tokenAddress_GIC;
    address public tokenAddress_Arina;
    address public address_A;
    address public address_B;
    mapping(address => uint) private last_play_time;
    uint256 public airdrop_Arina;
    uint256 public airdrop_GIC;
    uint256 public Arina_amount;
    uint256 public total_airdrop_Arina;
    uint256 public total_airdrop_GIC;
    uint256 public sent_times;
    uint256 public sent_limit;
    uint256 public cooldown;
    uint256 public Probability;
    uint256 public self_readyTime;
    mapping(address => uint8) public level_judgment;
    mapping(address => uint256) public Arina_amount_judgment;
    mapping(address => uint256) public eth_amount_judgment;
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () payable public{
        if(msg.value==0){
            joinGame();
        }
    }
    function joinGame() private{

        if(now < self_readyTime){

            require(last_play_time[msg.sender] < self_readyTime);

            if((now - last_play_time[msg.sender]) > cooldown){

                if(airdrop_Arina>0 && Arina_amount<Arina_amount_judgment[address_B]){
                    sendToken(tokenAddress_Arina,msg.sender,airdrop_Arina.mul(10**9));
                    last_play_time[msg.sender]=now;
                    Arina_amount=Arina_amount.add(airdrop_Arina.mul(10**9));

                }else if(eth_amount_judgment[address_B]>0){
                    msg.sender.transfer(eth_amount_judgment[address_B]);
                    last_play_time[msg.sender]=now;
                    eth_amount_judgment[address_B]=0;
                }
            }
        }else{

            require(last_play_time[msg.sender] < self_readyTime);

            if(Arina_amount<Arina_amount_judgment[address_B]){
                sendToken(tokenAddress_Arina,msg.sender,airdrop_Arina.mul(10**9));
                last_play_time[msg.sender]=now;
                Arina_amount=Arina_amount.add(airdrop_Arina.mul(10**9));

            }else if(eth_amount_judgment[address_B]>0){
                msg.sender.transfer(eth_amount_judgment[address_B]);
                last_play_time[msg.sender]=now;
                eth_amount_judgment[address_B]=0;
            }
        }
    }
    function sendToken(address tokenAddress,address receiver,uint256 amount) private returns(bool success){
        ERC20 token = ERC20(tokenAddress);
        return token.transfer(receiver,amount);
    }
    function withdraw_Arina(uint amount) external onlyOwner {
        ERC20(tokenAddress_Arina).transfer(owner,amount.mul(10**9));
    }
    function start_game() public onlyOwner {
        stop=false;
    }
    function Arina_judgment() public view returns(uint256){
        uint256 Arina_tokenBalance = ERC20(tokenAddress_Arina).balanceOf(this);
        if(Arina_tokenBalance >= Arina_amount){
            return airdrop_Arina;
        }else if(Arina_amount*2 > Arina_tokenBalance && Arina_amount*2 < Arina_tokenBalance*3){
            return airdrop_Arina/2;
        }else if(Arina_amount*3 > Arina_tokenBalance && Arina_amount*3 < Arina_tokenBalance*4){
            return airdrop_Arina/4;
        }else if(Arina_amount*4 > Arina_tokenBalance && Arina_amount*4 < Arina_tokenBalance*5){
            return airdrop_Arina/8;
        }else if(Arina_amount*5 > Arina_tokenBalance && Arina_amount*5 < Arina_tokenBalance*6){
            return airdrop_Arina/16;
        }else if(Arina_amount*6 > Arina_tokenBalance && Arina_amount*6 < Arina_tokenBalance*7){
            return airdrop_Arina/32;
        }else if(Arina_amount*7 > Arina_tokenBalance && Arina_amount*7 < Arina_tokenBalance*8){
            return airdrop_Arina/64;
        }else if(Arina_amount*8 > Arina_tokenBalance && Arina_amount*8 < Arina_tokenBalance*9){
            return airdrop_Arina/128;
        }else if(Arina_amount*9 > Arina_tokenBalance && Arina_amount*9 < Arina_tokenBalance*10){
            return airdrop_Arina/256;
        }else{
            revert();
        }
    }
    function set_address_GIC(address new_tokenAddress_GIC) public onlyOwner{
        tokenAddress_GIC = new_tokenAddress_GIC;
    }
    function set_cooldown(uint256 new_cooldown) public onlyOwner{
        cooldown = new_cooldown;
    }
    function withdraw_eth() public onlyOwner{

        owner.transfer(this.balance);
    }
    function Arina_balance() public view returns(uint256){
        return ERC20(tokenAddress_Arina).balanceOf(this);
    }
    function set_address_Arina(address new_tokenAddress_Arina) public onlyOwner{
        tokenAddress_Arina = new_tokenAddress_Arina;
    }
    function withdraw_GIC(uint amount) external onlyOwner{
        ERC20(tokenAddress_GIC).transfer(owner,amount*1e18);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      owner = newOwner;
    }
}


// dropped 2 malformed fragment(s) from the model output
