pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Interface {
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

interface GICInterface {
    function myBalanceOf(address _owner) public view returns (uint256);
    function myAllowance(address _owner, address _spender) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
}

contract GameContract {
    using SafeMath for uint256;
    address public owner;
    bool public stop;
    address public tokenAddress_A;
    address public address_A;
    address public address_B;
    address public tokenAddress_GIC;
    mapping(address => uint) readyTime;
    uint public airdrop_Arina;
    uint public airdrop_GIC;
    uint public total_airdrop_Arina;
    uint public total_airdrop_GIC;
    uint public sent_times;
    uint public sent_limit;
    uint public cooldown;
    uint[3] public Probability;
    uint public self_readyTime;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw_Arina(uint amount) external onlyOwner{
        ERC20Interface(tokenAddress_A).transfer(owner,amount*10**6);
    }
    function start_game() public onlyOwner{
        stop = false;
    }
    function Arina_judgment() public view returns(uint){
        uint Arina_balance = ERC20Interface(tokenAddress_A).balanceOf(this);
        if(Arina_balance >= total_airdrop_Arina / 2){
            return airdrop_Arina;
        }else{
            if(total_airdrop_Arina / 2 > Arina_balance && Arina_balance >= total_airdrop_Arina / 4){
                return total_airdrop_Arina / 2;
            }else{
                if(total_airdrop_Arina / 4 > Arina_balance && Arina_balance >= total_airdrop_Arina / 8){
                    return total_airdrop_Arina / 4;
                }else{
                    if(total_airdrop_Arina / 8 > Arina_balance && Arina_balance >= total_airdrop_Arina / 16){
                        return total_airdrop_Arina / 8;
                    }else{
                        if(total_airdrop_Arina / 16 > Arina_balance && Arina_balance >= total_airdrop_Arina / 32){
                            return total_airdrop_Arina / 16;
                        }else{
                            if(total_airdrop_Arina / 32 > Arina_balance && Arina_balance >= total_airdrop_Arina / 64){
                                return total_airdrop_Arina / 32;
                            }else{
                                if(total_airdrop_Arina / 64 > Arina_balance && Arina_balance >= total_airdrop_Arina / 128){
                                    return total_airdrop_Arina / 64;
                                }else{
                                    if(total_airdrop_Arina / 128 > Arina_balance && Arina_balance >= total_airdrop_Arina / 256){
                                        return total_airdrop_Arina / 128;
                                    }else{
                                        if(total_airdrop_Arina / 256 > Arina_balance && Arina_balance >= total_airdrop_Arina / 512){
                                            return total_airdrop_Arina / 256;
                                        }else{
                                            revert();
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    function Arina_amount() public view returns(uint amount, uint level, uint judge){
        amount = Arina_amount_judgment(level_judgment(msg.sender),readyTime[msg.sender]);
    }
    function set_address_B(address _address_B) public onlyOwner{
        address_B = _address_B;
    }
    function set_address_A(address _address_A) public onlyOwner{
        address_A = _address_A;
    }
    function view_readyTime(address _player) public view returns(uint){
        if(now < readyTime[_player]){
            return 0;
        }else{
            return now-readyTime[_player];
        }
    }
    function play_paper() public payable{
        play(0);
    }
    function play(uint8 _choice) private{

        require(stop==false);
        require(now>=readyTime[msg.sender]);
        require(sent_times<sent_limit);

        uint amount = msg.value.mul(Probability[_choice]).div(10000);
        require(amount>0);

        if(_choice==0){
            require(ERC20Interface(tokenAddress_A).transfer(address_A,amount));
        }else if(_choice==1){
            require(ERC20Interface(tokenAddress_A).transfer(address_B,amount));
        }else if(_choice==2){
            require(ERC20Interface(tokenAddress_GIC).transfer(address_A,amount));
        }

        if(_choice==0){
            airdrop_Arina=airdrop_Arina.add(amount.div(10));
            total_airdrop_Arina=total_airdrop_Arina.add(amount.div(10));
        }else if(_choice==1){
            airdrop_Arina=airdrop_Arina.sub(amount.div(10));
            total_airdrop_Arina=total_airdrop_Arina.sub(amount.div(10));
        }else if(_choice==2){
            airdrop_GIC=airdrop_GIC.add(amount.div(10));
            total_airdrop_GIC=total_airdrop_GIC.add(amount.div(10));
        }

        sent_times++;
        readyTime[msg.sender]=now+cooldown;
    }
    function stop_game() public onlyOwner{
        stop = true;
    }
    function play_scissors() public payable{
        play(1);
    }
    function tokenAddress_Arina() public view returns (address) {
        return address_A;
    }
    function level_judgment(address _address) public view returns (uint8){
        uint balance = ERC20Interface(tokenAddress_A).balanceOf(_address);
        if(balance <= 50000000000000000000){
            return 1;
        }else if(50000000000000000000 < balance && balance <= 100000000000000000000){
            return 2;
        }else if(100000000000000000000 < balance && balance <= 250000000000000000000){
            return 3;
        }else if(250000000000000000000 < balance && balance <= 500000000000000000000){
            return 4;
        }else if(500000000000000000000 < balance){
            return 5;
        }
    }
    function set_address_GIC(address _tokenAddress_GIC) external onlyOwner{
        tokenAddress_GIC = _tokenAddress_GIC;
    }
    function set_cooldown(uint _cooldown) public onlyOwner{
        cooldown = _cooldown;
    }
    function withdraw_eth() external onlyOwner{
        owner.transfer(address(this).balance);
    }
    function Arina_balance() public view returns(uint){
        return ERC20Interface(tokenAddress_A).balanceOf(this);
    }
    function set_address_Arina(address _tokenAddress_Arina) public onlyOwner{
        tokenAddress_A = _tokenAddress_Arina;
    }
    function Arina_amount_judgment(uint8 _level, uint amount) public pure returns(uint win_Arina, uint win_GIC, uint lose){
        if(_level==1){
            win_Arina=amount*5/10;
            win_GIC=amount*4/10;
            lose=amount/10;
        }else if(_level==2){
            win_Arina=amount*6/10;
            win_GIC=amount*3/10;
            lose=amount/10;
        }else if(_level==3){
            win_Arina=amount*7/10;
            win_GIC=amount*2/10;
            lose=amount/10;
        }else if(_level==4){
            win_Arina=amount*8/10;
            win_GIC=amount/10;
            lose=amount/10;
        }else if(_level==5){
            win_GIC=amount*9/10;
            lose=amount/10;
        }else{
            revert();
        }
    }
    function withdraw_GIC(uint amount) external onlyOwner{
        ERC20Interface(tokenAddress_GIC).transfer(owner,amount*1e18);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function eth_amount_judgment(uint8 number) public view returns(uint){
        if(number==1){
            return(1 ether);
        }else if(number==2){
            return(5 ether);
        }else if(number==3){
            return(10 ether);
        }else if(number==4){
            return(20 ether);
        }else if(number==5){
            return(50 ether);
        }else{
            revert();
        }
    }
}


// dropped 4 malformed fragment(s) from the model output
