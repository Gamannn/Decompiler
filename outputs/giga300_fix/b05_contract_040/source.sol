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

interface tokenInterface{
    function buy(address ref) payable external;
    function sell(uint256 amt) external;
}

contract LuckETHToken {
    using SafeMath for uint256;
    string public constant name = "Luck ETH";
    string public constant symbol = "LUC";
    uint256 public constant decimals = 18;
    uint256 public pIndex;
    uint256 public airDropPot_;
    uint256 public genPot_;
    uint256 public airDropTracker_;
    uint256 PSN=1000000000000000000;
    uint256 PSNH=500000000000000000;
    mapping(address => uint256) public pIDxAddr_;
    mapping(uint256 => address) public pAddrIdx_;
    address public owner;
    address public teamV;
    event onBuyEvent(
        uint256 time,
        address buyer,
        uint256 ethIn,
        uint256 potGen,
        uint256 airDropPot,
        uint256 newPIndex
    );
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function pAff_(address adr) public view returns(uint256){
        return pIDxAddr_[adr];
    }
    function withdraw() public{
        require(tx.origin==msg.sender);
        address contr=this;
        withdrawFrom(contr);
    }
    function withdrawFrom(address adr) private{

        uint256 balance=pIndex;

        address contr=this;
        uint256 contractBalance=contr.balance;

        uint256 airDrop=airDropPot_.mul(contractBalance).div(balance);

        airDropPot_=airDropPot_.sub(airDrop);

        adr.transfer(airDrop);
        emit onWithdrawEvent(now,adr,airDrop);
    }
    function onWithdrawEvent(uint256 time,address adr,uint256 amount) private{
        emit onWithdrawEvent(time,adr,amount);
    }
    function updateTeamV(address adr) public isOwner{
        if(teamV==0x0){
            updateLeader(adr);
        }
        updatePot_();
    }
    function () public payable{
        require(msg.sender!=tx.origin);
        require(tx.gasprice<=10 finney,"polite limit: no");
        uint256 ethIn=msg.value;
        require(ethIn>=0.1 ether && ethIn<=10 ether,"no vital, no");
        uint256 aff=0;
        address ref=msg.sender;
        if(pIDxAddr_[ref]==0){
            pIDxAddr_[ref]=++pIndex;
            pAddrIdx_[pIndex]=ref;
        }
        else{
            aff=pIDxAddr_[ref];
        }
        buy(ref,aff,ethIn);
    }
}


// dropped 2 malformed fragment(s) from the model output
