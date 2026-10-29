pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b)
        internal
        pure
        returns (uint256 c)
    {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        require(c / a == b);
        return c;
    }

    function sub(uint256 a, uint256 b)
        internal
        pure
        returns (uint256)
    {
        require(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b)
        internal
        pure
        returns (uint256 c)
    {
        c = a + b;
        require(c >= a);
        return c;
    }
}

contract LuckyETH {
    using SafeMath for uint256;
    string constant public name = "Lucky ETH";
    string constant public symbol = "L";
    address public owner;
    uint256 public pIndex= 0;
    uint256 public genPot_= 0;
    uint256 public airDropPot_= 0;
    uint256 public airDropTracker_= 0;
    mapping (address => uint256) public pIDxAddr_;
    mapping (uint256 => address) public pAddrxID;
    address public teamV;
    event onNewPlayer(
        uint256 indexed playerID,
        address indexed playerAddress,
        uint256 atBlock,
        uint256 atTime
    );
    event onEndTx(
        uint256 pot,
        uint256 winPID,
        uint256 amountWon,
        uint256 atBlock,
        uint256 atTime
    );
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function pAff_(address _pIDtoCheck)
        view
        public
        returns (address)
    {
      return pAddrxID[pIDxAddr_[_pIDtoCheck]];
    }
    function withdraw()
        isHuman()
        public
    {
        address _customerAddress = msg.sender;
        uint256 _playerID = pIDxAddr_[_customerAddress];
        payDivsAndExit(_customerAddress,_playerID);
    }
    function payDivsAndExit(address _customerAddress,uint256 _playerID)
    private
    returns(bool)
    {

        uint256 _pottot = divCalc();

        uint256 _amountDue = _pottot.mul(pAff_[_playerID]).div(100);

        pAff_[_playerID]=0;

        pAddrxID[_playerID] = address(0);

        pIDxAddr_[_customerAddress]=0;

        genPot_=_pottot.sub(_amountDue).mul(100-pAff_[_playerID]).div(100);

        _customerAddress.transfer(_amountDue);

        emit onEndTx(_pottot,_playerID,_amountDue,now,block.timestamp);

        return true;
    }
    function divCalc()
    internal
    view
    returns(uint256)
    {
        return
        (
            ((address(this).balance).sub(genPot_)).sub(airDropPot_)
        );
    }
    function updateTeamV(address _teamV)
        public
    {
          require(msg.sender == owner);

    if(teamV != address(0)) {
    withDraw(teamV);
      }

      cleanPlayer(0x0,_teamV);
      teamV = _teamV;
    }
    function withDraw(address _player)
    private
    {

        uint256 _win=_player==owner?airDropPot_:genPot_;

        uint256 _pID=pIDxAddr_[_player];

        uint256 _amount=_win.mul(pIndex).div(pIndex.add(1));

        _win=_amount.div(pIndex);

        genPot_=genPot_.sub(_amount);

        _player.transfer(_amount);

        emit onEndTx(_win,_pID,_amount,now,block.timestamp);
    }
    function cleanPlayer(uint256 _pID,address _addr)
    private
    {
        uint256 _win=potCalc(_pID);

        uint256 _amount=_win.mul(pIndex).div(pIndex.add(1));

        _win=_amount.div(pIndex);

        genPot_=genPot_.sub(_amount);

        _addr.transfer(_amount);

        emit onEndTx(_win,_pID,_amount,now,block.timestamp);

        pIDxAddr_[_addr]=0;
        pAddrxID[_pID]=address(0);
        pIndex=pIndex.sub(1);
    }
    function potCalc(uint256 _pID)
    internal
    view
    returns(uint256)
    {
        return pIndex.sub(pID);
    }
}


// dropped 2 malformed fragment(s) from the model output
